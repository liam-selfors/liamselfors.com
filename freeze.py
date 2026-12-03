"""Render the Flask site to static HTML in ./build for GitHub Pages."""
from flask_frozen import Freezer

from app import app

app.config['FREEZER_DESTINATION'] = 'build'
app.config['FREEZER_REMOVE_EXTRA_FILES'] = True
freezer = Freezer(app)

if __name__ == '__main__':
	freezer.freeze()
