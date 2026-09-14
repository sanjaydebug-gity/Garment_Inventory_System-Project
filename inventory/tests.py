import decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from inventory.models import Category, Garment, Sale, Purchase, ActivityLog
from inventory.forms import GarmentForm, SaleForm, PurchaseForm


class PreLaunchFunctionalityTests(TestCase):
    """Full functional test suite for core inventory operations."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testmanager', password='TestPassword123!')
        self.other_user = User.objects.create_user(username='othermanager', password='TestPassword123!')
        self.category = Category.objects.create(name='Shirts')

        # Log in test user
        self.client.login(username='testmanager', password='TestPassword123!')

        # Initial garment
        self.garment = Garment.objects.create(
            name='Oxford Classic Blue',
            category=self.category,
            size='L',
            color='Blue',
            quantity=50,
            price=decimal.Decimal('1299.00'),
            supplier='Vogue Mills',
            owner=self.user
        )

    def test_garment_list_view(self):
        """Test garment list view renders user's garments."""
        response = self.client.get(reverse('garment_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Oxford Classic Blue')

    def test_add_garment(self):
        """Test adding a new garment assigns the logged-in owner."""
        response = self.client.post(reverse('garment_add'), {
            'name': 'Linen Summer White',
            'category': self.category.id,
            'size': 'M',
            'color': 'White',
            'quantity': 25,
            'price': '899.00',
            'supplier': 'Fabrics Inc',
            'description': 'Pure summer linen',
        })
        self.assertEqual(response.status_code, 302)
        new_garment = Garment.objects.get(name='Linen Summer White')
        self.assertEqual(new_garment.owner, self.user)
        self.assertEqual(new_garment.quantity, 25)

    def test_edit_garment(self):
        """Test editing an existing garment."""
        response = self.client.post(reverse('garment_edit', kwargs={'pk': self.garment.pk}), {
            'name': 'Oxford Classic Navy Blue',
            'category': self.category.id,
            'size': 'XL',
            'color': 'Navy Blue',
            'quantity': 45,
            'price': '1399.00',
            'supplier': 'Vogue Mills',
            'description': 'Updated fabric',
        })
        self.assertEqual(response.status_code, 302)
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.name, 'Oxford Classic Navy Blue')
        self.assertEqual(self.garment.quantity, 45)

    def test_delete_garment(self):
        """Test deleting a garment."""
        response = self.client.post(reverse('garment_delete', kwargs={'pk': self.garment.pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Garment.objects.filter(pk=self.garment.pk).exists())

    def test_add_sale_reduces_stock(self):
        """Test adding a sale decreases garment quantity by quantity_sold."""
        initial_stock = self.garment.quantity
        response = self.client.post(reverse('sale_add'), {
            'garment': self.garment.id,
            'quantity_sold': 10,
            'sale_price': '1499.00',
            'customer_name': 'Acme Retail',
        })
        self.assertEqual(response.status_code, 302)
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.quantity, initial_stock - 10)
        self.assertEqual(Sale.objects.filter(garment=self.garment, owner=self.user).count(), 1)

    def test_delete_sale_restores_stock(self):
        """Test deleting a sale automatically restores the garment stock."""
        sale = Sale.objects.create(
            garment=self.garment,
            quantity_sold=8,
            sale_price=decimal.Decimal('1500.00'),
            owner=self.user
        )
        self.garment.quantity -= 8
        self.garment.save()
        stock_before_delete = self.garment.quantity

        response = self.client.post(reverse('sale_delete', kwargs={'pk': sale.pk}))
        self.assertEqual(response.status_code, 302)
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.quantity, stock_before_delete + 8)

    def test_add_purchase_increases_stock(self):
        """Test adding a purchase increases stock quantity."""
        initial_stock = self.garment.quantity
        response = self.client.post(reverse('purchase_add'), {
            'garment': self.garment.id,
            'quantity_bought': 20,
            'purchase_price': '700.00',
            'supplier_name': 'Vogue Mills',
        })
        self.assertEqual(response.status_code, 302)
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.quantity, initial_stock + 20)
        self.assertEqual(Purchase.objects.filter(garment=self.garment, owner=self.user).count(), 1)

    def test_delete_purchase_restores_stock(self):
        """Test deleting a purchase decreases the garment stock back."""
        purchase = Purchase.objects.create(
            garment=self.garment,
            quantity_bought=15,
            purchase_price=decimal.Decimal('650.00'),
            owner=self.user
        )
        self.garment.quantity += 15
        self.garment.save()
        stock_before_delete = self.garment.quantity

        response = self.client.post(reverse('purchase_delete', kwargs={'pk': purchase.pk}))
        self.assertEqual(response.status_code, 302)
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.quantity, stock_before_delete - 15)

    def test_dashboard_loading(self):
        """Test dashboard renders with accurate inventory metrics."""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('total_garments', response.context)
        self.assertIn('total_sales_amount', response.context)
        self.assertIn('inventory_value', response.context)

    def test_reports_generation(self):
        """Test reports page generates summary statistics."""
        response = self.client.get(reverse('reports'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('total_sales_amount', response.context)
        self.assertIn('profit', response.context)

    def test_stock_alerts_categorization(self):
        """Test stock alerts group items into low, medium, and good stock levels."""
        # Low stock: < 5
        self.garment.quantity = 3
        self.garment.save()

        # Medium stock: 5 to 19
        Garment.objects.create(
            name='Medium Stock Shirt', category=self.category, size='M',
            color='Grey', quantity=12, price=decimal.Decimal('500.00'), owner=self.user
        )
        # Good stock: >= 20
        Garment.objects.create(
            name='High Stock Shirt', category=self.category, size='S',
            color='Green', quantity=35, price=decimal.Decimal('600.00'), owner=self.user
        )

        response = self.client.get(reverse('alerts'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['low_stock']), 1)
        self.assertEqual(len(response.context['medium_stock']), 1)
        self.assertEqual(len(response.context['good_stock']), 1)


class PreLaunchErrorHandlingTests(TestCase):
    """Test error handling, form boundaries, and invalid submissions."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='tester', password='TestPassword123!')
        self.category = Category.objects.create(name='Denim')
        self.client.login(username='tester', password='TestPassword123!')

        self.garment = Garment.objects.create(
            name='Raw Indigo Denim',
            category=self.category,
            size='M',
            color='Indigo',
            quantity=10,
            price=decimal.Decimal('2499.00'),
            owner=self.user
        )

    def test_negative_quantity_garment_form(self):
        """Form validation should reject negative garment quantity."""
        form = GarmentForm(data={
            'name': 'Invalid Quantity Garment',
            'category': self.category.id,
            'size': 'M',
            'color': 'Black',
            'quantity': -5,
            'price': '500.00',
        })
        self.assertFalse(form.is_valid())
        self.assertIn('Quantity cannot be negative.', form.non_field_errors())

    def test_negative_price_garment_form(self):
        """Form validation should reject negative price."""
        form = GarmentForm(data={
            'name': 'Invalid Price Garment',
            'category': self.category.id,
            'size': 'M',
            'color': 'Black',
            'quantity': 5,
            'price': '-100.00',
        })
        self.assertFalse(form.is_valid())
        self.assertIn('Price cannot be negative.', form.non_field_errors())

    def test_sell_more_than_available_stock_rejected(self):
        """Cannot record a sale with quantity greater than available stock."""
        initial_stock = self.garment.quantity
        response = self.client.post(reverse('sale_add'), {
            'garment': self.garment.id,
            'quantity_sold': initial_stock + 25,
            'sale_price': '2499.00',
        })
        self.garment.refresh_from_db()
        self.assertEqual(self.garment.quantity, initial_stock)
        self.assertEqual(Sale.objects.filter(garment=self.garment).count(), 0)

    def test_access_nonexistent_garment_returns_redirect_or_404(self):
        """Accessing a non-existent garment edit or delete handles safely."""
        response = self.client.get(reverse('garment_edit', kwargs={'pk': 999999}))
        self.assertIn(response.status_code, [302, 404])


class PreLaunchSecurityTests(TestCase):
    """Test security, access control, multi-tenant isolation, and authentication."""

    def setUp(self):
        self.client = Client()
        self.user_a = User.objects.create_user(username='tenant_a', password='PasswordA123!')
        self.user_b = User.objects.create_user(username='tenant_b', password='PasswordB123!')
        self.category = Category.objects.create(name='Pants')

        # Garment owned by User A
        self.garment_a = Garment.objects.create(
            name='Tenant A Chinos',
            category=self.category,
            size='32',
            color='Khaki',
            quantity=20,
            price=decimal.Decimal('1800.00'),
            owner=self.user_a
        )

    def test_unauthenticated_user_redirected_to_login(self):
        """Protected endpoints redirect unauthenticated users to inventory_login."""
        protected_urls = [
            reverse('dashboard'),
            reverse('garment_list'),
            reverse('sale_list'),
            reverse('purchase_list'),
            reverse('reports'),
            reverse('alerts'),
        ]
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertTrue(response.url.startswith(reverse('inventory_login')))

    def test_multi_tenant_isolation_garment_list(self):
        """User B cannot see User A's garments in the list view."""
        self.client.login(username='tenant_b', password='PasswordB123!')
        response = self.client.get(reverse('garment_list'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Tenant A Chinos')

    def test_multi_tenant_cannot_edit_other_user_garment(self):
        """User B cannot edit User A's garment."""
        self.client.login(username='tenant_b', password='PasswordB123!')
        response = self.client.post(reverse('garment_edit', kwargs={'pk': self.garment_a.pk}), {
            'name': 'Hacked Chinos',
            'category': self.category.id,
            'size': '32',
            'color': 'Black',
            'quantity': 100,
            'price': '10.00',
        })
        self.garment_a.refresh_from_db()
        self.assertEqual(self.garment_a.name, 'Tenant A Chinos')

    def test_multi_tenant_cannot_delete_other_user_garment(self):
        """User B cannot delete User A's garment."""
        self.client.login(username='tenant_b', password='PasswordB123!')
        self.client.post(reverse('garment_delete', kwargs={'pk': self.garment_a.pk}))
        self.assertTrue(Garment.objects.filter(pk=self.garment_a.pk).exists())

    def test_secure_password_hashing(self):
        """User passwords must be securely hashed and not stored in plain text."""
        self.assertTrue(self.user_a.password.startswith('pbkdf2_sha256$'))
        self.assertFalse('PasswordA123!' in self.user_a.password)
