#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instagram Login Page - Flask Application
A demonstration Instagram login page interface
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    """Redirect to login page"""
    return redirect(url_for('login'))

@app.route('/login', methods=['GET'])
def login():
    """Display Instagram login page"""
    return render_template('instagram_login.html')

@app.route('/login', methods=['POST'])
def login_post():
    """Handle login form submission"""
    username = request.form.get('username')
    password = request.form.get('password')
    
    # This is a demonstration - in a real application, you would validate credentials
    if username and password:
        return jsonify({
            'status': 'success',
            'message': f'Login attempt received for: {username}',
            'note': 'This is a demonstration page only'
        })
    else:
        return jsonify({
            'status': 'error',
            'message': 'Please enter both username and password'
        }), 400

@app.route('/accounts/password/reset/')
def password_reset():
    """Password reset page placeholder"""
    return "<h1>Password Reset</h1><p>This is a demonstration page.</p>"

@app.route('/accounts/emailsignup/')
def signup():
    """Signup page placeholder"""
    return "<h1>Sign Up</h1><p>This is a demonstration page.</p>"

if __name__ == '__main__':
    # Run the Flask development server
    app.run(host='0.0.0.0', port=5000, debug=True)
