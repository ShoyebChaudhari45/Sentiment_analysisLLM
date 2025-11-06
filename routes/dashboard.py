from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.analysis import Analysis

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/', methods=['GET', 'POST'])
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    analysis_result = None
    if request.method == 'POST':
        product_name = request.form['product_name']
        product_price = request.form['product_price']
        reviews = [request.form[f'review{i}'] for i in range(1, 6) if request.form.get(f'review{i}')]
        if len(reviews) < 2:
            flash('At least 2 reviews are required')
            return render_template('dashboard.html')
        sentiment, feedback = Analysis.analyze_sentiment(product_name, product_price, reviews)
        Analysis.save_analysis(session['user_id'], product_name, product_price, reviews)
        analysis_result = {
            'product_name': product_name,
            'product_price': product_price,
            'reviews': reviews,
            'sentiment': sentiment,
            'feedback': feedback
        }
        flash('Analysis completed and saved successfully')
    return render_template('dashboard.html', analysis_result=analysis_result)
