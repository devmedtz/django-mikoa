from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from mikoa.models import Region, District


class RegionModelTest(TestCase):
    """Test cases for the Region model."""
    
    def setUp(self):
        """Set up test data."""
        self.region_data = {
            'name': 'Test Region',
            'capital': 'Test Capital',
            'districts': 5,
            'postcode': '12xxx',
            'zone': 'Test Zone',
            'population': 1000000,
            'area': '50000'
        }
    
    def test_create_region(self):
        """Test creating a region with valid data."""
        region = Region.objects.create(**self.region_data)
        self.assertEqual(region.name, 'Test Region')
        self.assertEqual(region.capital, 'Test Capital')
        self.assertEqual(region.districts, 5)
        self.assertEqual(str(region), 'Test Region')
    
    def test_region_name_uniqueness(self):
        """Test that region names must be unique."""
        Region.objects.create(**self.region_data)
        with self.assertRaises(IntegrityError):
            Region.objects.create(**self.region_data)
    
    def test_region_string_representation(self):
        """Test the string representation of region."""
        region = Region.objects.create(**self.region_data)
        self.assertEqual(str(region), 'Test Region')


class DistrictModelTest(TestCase):
    """Test cases for the District model."""
    
    def setUp(self):
        """Set up test data."""
        self.region = Region.objects.create(
            name='Test Region',
            capital='Test Capital',
            districts=2,
            postcode='12xxx',
            zone='Test Zone',
            population=1000000,
            area='50000'
        )
        self.district_data = {
            'name': 'Test District',
            'region': self.region,
            'population': 500000
        }
    
    def test_create_district(self):
        """Test creating a district with valid data."""
        district = District.objects.create(**self.district_data)
        self.assertEqual(district.name, 'Test District')
        self.assertEqual(district.region, self.region)
        self.assertEqual(district.population, 500000)
        self.assertEqual(str(district), 'Test District')
    
    def test_district_name_uniqueness(self):
        """Test that district names must be unique."""
        District.objects.create(**self.district_data)
        with self.assertRaises(IntegrityError):
            District.objects.create(**self.district_data)
    
    def test_district_region_relationship(self):
        """Test the relationship between district and region."""
        district = District.objects.create(**self.district_data)
        self.assertEqual(district.region.name, 'Test Region')
        self.assertIn(district, self.region.district_set.all())
    
    def test_district_string_representation(self):
        """Test the string representation of district."""
        district = District.objects.create(**self.district_data)
        self.assertEqual(str(district), 'Test District')


class RegionDistrictIntegrationTest(TestCase):
    """Integration tests for Region and District models."""
    
    def setUp(self):
        """Set up test data with multiple regions and districts."""
        # Create test region (not conflicting with existing data)
        self.test_region = Region.objects.create(
            name='Test Region Integration',
            capital='Test Capital City',
            districts=3,
            postcode='99xxx',  # Use unique postcode
            zone='Test Zone',
            population=4364541,
            area='1393'
        )
        
        # Create districts for test region
        District.objects.create(
            name='Test District A',
            region=self.test_region,
            population=1775049
        )
        District.objects.create(
            name='Test District B',
            region=self.test_region,
            population=1368881
        )
        District.objects.create(
            name='Test District C',
            region=self.test_region,
            population=1220611
        )
    
    def test_region_districts_count(self):
        """Test that region has correct number of districts."""
        districts_count = self.test_region.district_set.count()
        self.assertEqual(districts_count, 3)
    
    def test_total_district_population(self):
        """Test calculating total population from districts."""
        total_pop = sum(
            district.population 
            for district in self.test_region.district_set.all()
        )
        # Total should be close to region population
        self.assertEqual(total_pop, 4364541)
    
    def test_query_districts_by_region(self):
        """Test querying districts by region."""
        test_districts = District.objects.filter(region__name='Test Region Integration')
        self.assertEqual(test_districts.count(), 3)
        district_names = [d.name for d in test_districts]
        self.assertIn('Test District A', district_names)
        self.assertIn('Test District B', district_names)
        self.assertIn('Test District C', district_names)


class ModelValidationTest(TestCase):
    """Test model validation and edge cases."""
    
    def test_region_with_minimal_data(self):
        """Test creating region with only required fields."""
        region = Region.objects.create(name='Minimal Region')
        self.assertEqual(region.name, 'Minimal Region')
        self.assertIsNone(region.capital)
        self.assertIsNone(region.population)
    
    def test_district_without_population(self):
        """Test creating district without population data."""
        region = Region.objects.create(name='Test Region')
        district = District.objects.create(
            name='Test District',
            region=region
        )
        self.assertEqual(district.name, 'Test District')
        self.assertIsNone(district.population)
