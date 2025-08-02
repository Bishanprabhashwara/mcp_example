from flask import render_template
from app.main import bp

@bp.route('/')
def index():
    """Main chat interface route."""
    return render_template('index.html') 