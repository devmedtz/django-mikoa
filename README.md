# 🇹🇿 Django Mikoa

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Django Version](https://img.shields.io/badge/django-4.2%2B-green.svg)](https://docs.djangoproject.com/)
[![PyPI version](https://badge.fury.io/py/django-mikoa.svg)](https://badge.fury.io/py/django-mikoa)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive Django application providing complete Tanzania administrative divisions data, including regions, districts, and more. Perfect for building location-aware applications with Tanzanian geographical data.

> **Mikoa** means "regions" in Swahili 🗺️

## ✨ Features

- 🏛️ **Complete Regions Data**: All 31 regions with capitals, population, area, and postal codes
- 🏘️ **Districts Information**: Comprehensive district data linked to their respective regions
- 🌍 **Geographical Zones**: Northern, Central, Lake, Coastal, Southern Highlands, and Zanzibar
- 🚀 **Django 5.1+ Support**: Updated for modern Django versions
- 📊 **Real Census Data**: Based on official Tanzania census information
- 🔗 **Easy Integration**: Simple models with intuitive relationships

## 🎯 Current Coverage

- ✅ **Regions** (31 regions with complete metadata)
- ✅ **Districts** (185+ districts with population data)
- 🚧 **Wards** (Coming soon!)
- 🚧 **Villages/Streets** (Planned)

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Django 4.2 or higher
- pip or pipenv

### Installation

#### Option 1: Using pip
```bash
pip install django-mikoa
```

#### Option 2: Using pipenv
```bash
pipenv install django-mikoa
```

#### Option 3: From source
```bash
git clone https://github.com/devmed/django-mikoa.git
cd django-mikoa
pip install -e .
```

### Setup

1. **Add to INSTALLED_APPS**:
```python
# settings.py
INSTALLED_APPS = [
    # ... your other apps
    'mikoa',
]
```

2. **Run migrations**:
```bash
python manage.py migrate
```

3. **Load initial data** (optional):
```bash
python manage.py loaddata mikoa
```

## 📖 Usage Examples

### Basic Queries

#### Get all regions
```python
from mikoa.models import Region

# Get all regions
regions = Region.objects.all()
for region in regions:
    print(f"{region.name} - Capital: {region.capital}")
```

#### Get districts in a specific region
```python
from mikoa.models import Region, District

# Get Dar es Salaam region
dar = Region.objects.get(name="Dar es Salaam")

# Get all districts in Dar es Salaam
districts = dar.district_set.all()
for district in districts:
    print(f"{district.name} (Pop: {district.population:,})")
```

### Advanced Usage

#### Filter by zone
```python
# Get all regions in the Northern zone
northern_regions = Region.objects.filter(zone="Northern")
print(f"Northern Zone has {northern_regions.count()} regions")
```

#### Search districts by population
```python
# Get districts with population over 500,000
populous_districts = District.objects.filter(population__gt=500000)
for district in populous_districts:
    print(f"{district.name}: {district.population:,} people")
```

#### Create dependent dropdowns (AJAX)
```python
# views.py
from django.http import JsonResponse
from mikoa.models import District

def get_districts(request):
    region_id = request.GET.get('region_id')
    districts = District.objects.filter(region_id=region_id).values('id', 'name')
    return JsonResponse(list(districts), safe=False)
```

### Template Usage

```html
<!-- Display regions in template -->
<select name="region" id="region-select">
    {% for region in regions %}
    <option value="{{ region.id }}">{{ region.name }}</option>
    {% endfor %}
</select>

<select name="district" id="district-select">
    <!-- Populated via AJAX -->
</select>
```

## 🗺️ Data Structure

### Region Model
```python
class Region(models.Model):
    name = models.CharField(max_length=200, unique=True)
    capital = models.CharField(max_length=200)
    districts = models.PositiveIntegerField()  # Number of districts
    postcode = models.CharField(max_length=50)  # Postal code prefix
    zone = models.CharField(max_length=100)     # Geographical zone
    population = models.IntegerField()
    area = models.CharField(max_length=50)      # Area in km²
```

### District Model
```python
class District(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, unique=True)
    population = models.IntegerField()
```

## 🧪 Development

### Running Tests
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage html
```

### Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and add tests
4. Run the test suite: `python manage.py test`
5. Commit your changes: `git commit -am 'Add feature'`
6. Push to the branch: `git push origin feature-name`
7. Submit a Pull Request

## 📊 Data Sources

The geographical data is sourced from:
- [Tanzania National Bureau of Statistics](https://www.nbs.go.tz/)
- [Tanzania Locations Database](https://github.com/HackEAC/tanzania-locations-db)
- Official government publications

## 🤝 Community

- 🌟 **Star this repository** if you find it useful!
- 🐛 **Report bugs** via [GitHub Issues](https://github.com/devmed/django-mikoa/issues)
- 💡 **Feature requests** are welcome!
- 📧 **Questions?** Open a discussion or contact the maintainers

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Tanzania National Bureau of Statistics for census data
- HackEAC team for the original location database
- All contributors who help improve this package

## 🔄 Changelog

### v0.0.4 (Latest)
- ✅ Django 5.1 support
- ✅ Python 3.10+ support
- ✅ Improved documentation
- ✅ Better data validation

### v0.0.3
- ✅ Basic regions and districts functionality
- ✅ CSV data import

---

**Made with ❤️ for the Tanzanian developer community**

> "Umoja ni nguvu, utengano ni udhaifu" - Unity is strength, division is weakness
