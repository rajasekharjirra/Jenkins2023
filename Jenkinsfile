#!/usr/bin/env groovy

node {
    def workspace = pwd()
    def app_name = 'Jenkins2023'
    def python_version = '3.9'
    
    try {
        // Stage 1: Checkout
        stage('Checkout') {
            echo '========== Checkout Stage =========='
            checkout scm
            echo "Workspace: ${workspace}"
            echo "Branch: ${BRANCH_NAME ?: 'master'}"
        }
        
        // Stage 2: Build
        stage('Build') {
            echo '========== Build Stage =========='
            sh '''
                echo "Setting up Python environment..."
                python3 --version
                
                echo "Installing dependencies..."
                pip install --upgrade pip
                pip install -r requirements.txt
                
                echo "Build completed successfully!"
                ls -la
            '''
        }
        
        // Stage 3: Test
        stage('Test') {
            echo '========== Test Stage =========='
            sh '''
                echo "Running unit tests..."
                pip install pytest pytest-cov
                
                python3 -m pytest test_app.py -v --tb=short
                
                echo "Running code coverage..."
                python3 -m pytest test_app.py --cov=. --cov-report=term-missing
                
                echo "Tests completed successfully!"
            '''
        }
        
        // Stage 4: Deploy
        stage('Deploy') {
            echo '========== Deploy Stage =========='
            sh '''
                echo "Deploying application..."
                echo "Application: ${APP_NAME:=Jenkins2023}"
                echo "Python Version: ${PYTHON_VERSION:=3.9}"
                
                echo "Creating deployment artifacts..."
                mkdir -p build/dist
                cp app.py build/dist/
                cp requirements.txt build/dist/
                
                echo "Deployment artifacts created in build/dist/"
                ls -la build/dist/
                
                echo "Application deployed successfully!"
                echo "Start the application with: python3 app.py"
            '''
        }
        
        // Success message
        stage('Success') {
            echo '========== Pipeline Completed Successfully =========='
            echo "Build: ${BUILD_NUMBER}"
            echo "Status: SUCCESS"
        }
        
    } catch (Exception e) {
        echo "Pipeline failed with error: ${e.message}"
        currentBuild.result = 'FAILURE'
        throw e
    } finally {
        echo '========== Pipeline Cleanup =========='
        echo "Pipeline execution completed at: ${new Date()}"
    }
}
