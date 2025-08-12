#!/bin/bash

# Quick deployment script for Student Stress Prediction App
# Choose your preferred hosting platform below

echo "🚀 Student Stress Prediction App - Deployment Helper"
echo "=================================================="

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: Please run this script from the myapp directory"
    echo "   cd myapp && ./deploy.sh"
    exit 1
fi

echo "✅ Files ready for deployment:"
ls -la *.py *.txt *.joblib Procfile 2>/dev/null

echo ""
echo "📋 Choose your hosting platform:"
echo "1. Heroku (Free tier, easy setup)"
echo "2. Render (Free tier, always-on)"
echo "3. Railway (Modern platform)"
echo "4. Manual setup instructions"

read -p "Enter your choice (1-4): " choice

case $choice in
    1)
        echo "🔧 Setting up Heroku deployment..."
        if ! command -v heroku &> /dev/null; then
            echo "❌ Heroku CLI not found. Install it first:"
            echo "   brew install heroku/brew/heroku"
            exit 1
        fi
        
        echo "📝 Creating git repo..."
        git init
        git add .
        git commit -m "Deploy student stress prediction app"
        
        echo "🚀 Creating Heroku app..."
        read -p "Enter your app name (e.g., my-stress-predictor): " appname
        heroku create $appname
        
        echo "📤 Deploying to Heroku..."
        git push heroku main
        
        echo "✅ Deployment complete!"
        echo "🌐 Your app is live at: https://$appname.herokuapp.com"
        ;;
        
    2)
        echo "🔧 Render deployment instructions:"
        echo "1. Go to https://render.com and sign up"
        echo "2. Click 'New +' → 'Web Service'"
        echo "3. Choose 'Deploy an existing image' or 'Connect a repository'"
        echo "4. Upload your myapp folder or connect GitHub"
        echo "5. Set these settings:"
        echo "   - Build Command: pip install -r requirements.txt"
        echo "   - Start Command: gunicorn app:app"
        echo "   - Environment: Python"
        echo "6. Click 'Deploy Web Service'"
        echo ""
        echo "✅ Your app will be live at: https://yourapp.onrender.com"
        ;;
        
    3)
        echo "🔧 Railway deployment instructions:"
        echo "1. Go to https://railway.app and sign up"
        echo "2. Click 'Deploy from GitHub' or 'Deploy Now'"
        echo "3. Upload your myapp folder"
        echo "4. Railway will auto-detect your Flask app"
        echo "5. Click 'Deploy'"
        echo ""
        echo "✅ Your app will be live at: https://yourapp.railway.app"
        ;;
        
    4)
        echo "📖 Manual deployment options:"
        echo ""
        echo "🐳 Docker deployment:"
        echo "1. Create Dockerfile:"
        echo "   FROM python:3.12"
        echo "   COPY . /app"
        echo "   WORKDIR /app"
        echo "   RUN pip install -r requirements.txt"
        echo "   CMD gunicorn app:app --bind 0.0.0.0:8000"
        echo ""
        echo "2. Build and run:"
        echo "   docker build -t stress-app ."
        echo "   docker run -p 8000:8000 stress-app"
        echo ""
        echo "☁️ Other platforms:"
        echo "- Vercel: vercel.com (serverless)"
        echo "- Netlify: netlify.com (with functions)"
        echo "- PythonAnywhere: pythonanywhere.com"
        echo "- DigitalOcean App Platform"
        echo "- AWS Elastic Beanstalk"
        ;;
        
    *)
        echo "❌ Invalid choice. Please run the script again."
        exit 1
        ;;
esac

echo ""
echo "🎉 Happy hosting! Your stress prediction app is ready to help students worldwide!"
