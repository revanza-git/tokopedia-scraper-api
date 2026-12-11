# Tokopedia Product Scraper API

A robust API service that scrapes product data from Tokopedia (Indonesian e-commerce platform) and provides it through RESTful endpoints. This project uses Selenium for web scraping and Flask for the API service, with PostgreSQL for data storage.

## 🛠️ Technology Stack

- **Python 3.10+**: Core programming language
- **Selenium 3.141.0**: Web automation and scraping
  - Uses Chrome in headless mode for efficient scraping
  - Handles dynamic content loading and pagination
  - Extracts product name, price, and rating
- **Flask 3.1.3**: Lightweight web framework for API endpoints
- **BeautifulSoup4 4.12.2**: HTML parsing and data extraction
- **Pandas 2.1.3**: Data manipulation and CSV export
- **PostgreSQL**: Database for storing scraped data
- **SQLAlchemy**: ORM for database operations
- **Python-dotenv**: Environment variable management

## 📋 Prerequisites

1. **Python 3.10 or higher**

   ```bash
   python --version
   ```

2. **Google Chrome Browser**

   - Download from: https://www.google.com/chrome/
   - Required for Selenium web scraping

3. **PostgreSQL Database**
   - Install PostgreSQL from: https://www.postgresql.org/download/
   - Create a database named `scraper_db`

## 🚀 Setup Instructions

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Create and activate virtual environment**

   ```bash
   # Create virtual environment
   python -m venv .venv

   # Activate virtual environment
   # On Windows:
   .venv\Scripts\activate
   # On Unix/MacOS:
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with the following content:

   ```
   # Database Configuration
   DB_USER=scraper
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=scraper_db

   # Scraper Configuration
   DEFAULT_SEARCH_URL=https://www.tokopedia.com/search?st=product&q=your_search_query
   DEFAULT_MAX_PAGES=5

   # Flask Configuration
   FLASK_ENV=development
   FLASK_DEBUG=1
   ```

5. **Initialize the database**

   ```bash
   python -c "from psql_utils import ConnectDatabase, InitializePostgreSQLDatabase; InitializePostgreSQLDatabase(ConnectDatabase())"
   ```

6. **Run the API server**
   ```bash
   python api.py
   ```
   The server will start on `http://localhost:5000`

## 📡 API Endpoints

1. **Health Check**

   ```bash
   GET http://localhost:5000/api/health
   ```

   Response:

   ```json
   {
     "status": "healthy",
     "environment": "development"
   }
   ```

2. **Scrape Products**
   ```bash
   POST http://localhost:5000/api/scrape
   ```
   Request body (optional):
   ```json
   {
     "url": "https://www.tokopedia.com/search?st=product&q=your_search",
     "max_pages": 3
   }
   ```
   Response:
   ```json
   {
     "status": "success",
     "count": 30,
     "products": [
       {
         "product_name": "Product Name",
         "product_price": "Rp 100.000",
         "product_rating": "4.8"
       }
     ]
   }
   ```

## 🔧 Project Structure

```
├── api.py              # Flask API endpoints
├── scraper.py          # Selenium scraping logic
├── psql_utils.py       # Database utilities
├── models.py           # Database models
├── requirements.txt    # Project dependencies
├── .env               # Environment variables
├── .env.example       # Example environment variables
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## 🛠️ Technical Implementation Details

1. **Selenium Scraping**

   - Uses headless Chrome for efficient scraping
   - Implements dynamic scrolling to load all products
   - Handles pagination automatically
   - Extracts product name, price, and rating
   - Robust error handling and retry mechanisms

2. **API Implementation**

   - RESTful endpoints for scraping operations
   - JSON response format
   - Error handling and status codes
   - Environment variable configuration
   - Rate limiting support

3. **Database Integration**

   - PostgreSQL for data persistence
   - SQLAlchemy ORM for database operations
   - Connection pooling for better performance
   - Structured data models
   - Efficient querying and filtering

4. **Web Interface**
   - Clean and responsive design
   - Grid layout for product display
   - Search phrase filtering
   - Product count tracking

## ⚠️ Common Issues and Solutions

1. **Chrome Driver Issues**

   - Ensure Chrome is installed and up to date
   - Check Chrome version matches ChromeDriver
   - Verify Chrome installation path
   - Use headless mode for better performance

2. **Database Connection**

   - Verify PostgreSQL is running
   - Check database credentials in .env
   - Ensure database exists
   - Check connection string format

3. **Scraping Issues**
   - Check internet connection
   - Verify URL is accessible
   - Monitor rate limiting
   - Check for website structure changes

## 📈 Future Improvements

1. Add rate limiting
2. Implement caching
3. Add more product details
4. Support for other e-commerce platforms
5. Add authentication for API endpoints
6. Implement proxy rotation
7. Add data export features
8. Implement search history

## 👨‍💻 Contact

For questions, suggestions, or collaboration:

- Email: revanza.raytama@gmail.com
- LinkedIn: [Revanza Raytama](https://www.linkedin.com/in/revanzaraytama/)

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.
