from flask import Flask, jsonify, request
from scraper import scrape_tokopedia
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

@app.route('/api/scrape', methods=['POST'])
def scrape_products():
    """
    API endpoint to scrape Tokopedia products
    Expected JSON body:
    {
        "url": "https://www.tokopedia.com/search?st=product&q=your_search",
        "max_pages": 5
    }
    Both parameters are optional and will use .env defaults if not provided
    """
    try:
        data = request.get_json() or {}
        url = data.get('url')
        max_pages = data.get('max_pages')
        
        df = scrape_tokopedia(url=url, max_pages=max_pages)
        
        if df is not None:
            # Convert DataFrame to list of dictionaries
            products = df.to_dict('records')
            return jsonify({
                'status': 'success',
                'count': len(products),
                'products': products
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Failed to scrape products'
            }), 500
            
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'environment': os.getenv('FLASK_ENV', 'development')
    })

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', '1') == '1'
    ) 