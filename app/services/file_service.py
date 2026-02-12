import os
from werkzeug.utils import secure_filename
from flask import current_app
from datetime import datetime


class FileService:
    """Service class for file upload operations following OOP principles"""
    
    @staticmethod
    def allowed_file(filename):
        """Check if file extension is allowed"""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']
    
    @staticmethod
    def save_uploaded_file(file):
        """Save uploaded file and return path"""
        if file and FileService.allowed_file(file.filename):
            # Create unique filename with timestamp
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            name, ext = os.path.splitext(filename)
            unique_filename = f"{name}_{timestamp}{ext}"
            
            # Save file
            upload_folder = current_app.config['UPLOAD_FOLDER']
            filepath = os.path.join(upload_folder, unique_filename)
            file.save(filepath)
            
            # Return relative path for database storage
            return os.path.join('uploads', unique_filename)
        
        return None
    
    @staticmethod
    def delete_file(filepath):
        """Delete uploaded file from filesystem"""
        try:
            full_path = os.path.join(current_app.config['UPLOAD_FOLDER'], 
                                    filepath.replace('uploads/', ''))
            if os.path.exists(full_path):
                os.remove(full_path)
                return True
        except Exception as e:
            print(f"Error deleting file: {e}")
        
        return False
    
    @staticmethod
    def get_file_size(file):
        """Get file size in bytes"""
        file.seek(0, os.SEEK_END)
        size = file.tell()
        file.seek(0)
        return size
    
    @staticmethod
    def validate_file_size(file):
        """Validate file size against max allowed"""
        max_size = current_app.config['MAX_CONTENT_LENGTH']
        file_size = FileService.get_file_size(file)
        return file_size <= max_size
