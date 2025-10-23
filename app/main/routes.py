from flask import render_template, request
from . import main
from ..models import Page, Explore

@main.route('/')
def alain():
    # Example: Query the page by its unique slug
    page_data = Page.query.filter_by(slug='alain').first()
    
    # 1. Check if the SQLAlchemy object was found
    if page_data:
        # If found, access attributes using DOT notation
        page_title = page_data.title
        page_description = page_data.description
        
    else:
        # 2. Handle case where page is not found (page_data is None)
        # Use a fallback dictionary and access its keys using BRACKET notation
        page_title = 'Page Not Found'
        page_description = 'The requested content page (slug: alain) could not be found in the database.'

    # 3. Render the template using the extracted variables
    return render_template('alain.html',
                           title=page_title,       # Variables are consistently strings now
                           description=page_description) # Variables are consistently strings now

@main.route('/explore')
def explore():
    # Retrieve the 'category' parameter from the URL query string
    forwarded_category = request.args.get('category', 'General')

    explore_data = Explore.query.filter_by(category=forwarded_category).first()

    # 1. Check if the SQLAlchemy object was found
    if explore_data:
        # If found, access attributes using DOT notation
        title = explore_data.title
        url = explore_data.url_for_link
        
    else:
        # 2. Handle case where page is not found (page_data is None)
        # Use a fallback dictionary and access its keys using BRACKET notation
        title = 'Text Not Found'
        url = 'main.alain'  # Default to alain page

    return render_template('explore.html', title=title, url=url, explore_data=explore_data)

@main.route('/showcase')
def showcase():
    # Retrieve the parameters passed from the button click (query string)
    forwarded_category = request.args.get('forwarded_category', 'Default Category')
    button_name = request.args.get('button_name', 'Default Name')
    button_content = request.args.get('button_content', 'No content provided.')
    image_path = request.args.get('image_path', None)
    
    return render_template('showcase.html',
                           forwarded_category=forwarded_category,
                           name=button_name,
                           content=button_content,
                           image_path=image_path)