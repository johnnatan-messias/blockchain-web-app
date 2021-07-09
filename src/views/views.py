import pandas as pd
from flask import Blueprint, jsonify, render_template

views_blueprint = Blueprint("views", __name__,
                            template_folder='templates', static_folder='static', static_url_path='/include/static')


@views_blueprint.route('/')
@views_blueprint.route('/index')
def index():
    return render_template('index.html', page_="Home", title='Home')


@views_blueprint.route('/about')
def about():
    return render_template('about.html', page_="About")


@views_blueprint.route('/contact')
def contact():
    return render_template('contact.html', page_="Contact")


@views_blueprint.route('/feerate')
def feerate():
    return render_template('feerate.html', page_="Feerate")


@views_blueprint.route('/tx-order')
def tx_order():
    return render_template('tx-order.html', page_="Tx order")


@views_blueprint.route('/days')
def days():
    return render_template('days.html', page_="Days")


@views_blueprint.route('/size_per_day')
def size_per_day():
    return render_template('size_per_day.html', page_="Size")


@views_blueprint.route('/btc_estimatefee')
def btc_estimatefee():
    return render_template('btc_estimatefee.html', page_="BTC Estimate Fee")
