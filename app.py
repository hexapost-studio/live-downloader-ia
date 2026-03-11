import os
import threading
from flask import Flask, render_template, request, jsonify

# Import the refactored download function
from download import download_video, check_ffmpeg

app = Flask(__name__)

# Ensure the base downloads directory exists
BASE_DOWNLOAD_DIR = "/downloads"
os.makedirs(BASE_DOWNLOAD_DIR, exist_ok=True)

# In-memory store for simplified task tracking
active_downloads = {}

def async_download(task_id, url, download_type, output_folder):
    """Run the download in a separate thread so we don't block the API"""
    try:
        active_downloads[task_id] = {"status": "downloading", "url": url, "folder": output_folder}
        success, message = download_video(url, download_type, custom_format=None, output_folder=output_folder)
        if success:
            active_downloads[task_id]["status"] = "completed"
            active_downloads[task_id]["message"] = message
        else:
            active_downloads[task_id]["status"] = "failed"
            active_downloads[task_id]["message"] = message
    except Exception as e:
         active_downloads[task_id]["status"] = "failed"
         active_downloads[task_id]["message"] = str(e)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/download', methods=['POST'])
def start_download():
    data = request.json
    if not data or 'url' not in data:
        return jsonify({"error": "URL is required"}), 400
        
    url = data['url']
    download_type = data.get('type', 'live')
    folder_name = data.get('folder', '').strip()
    
    # Sanitize folder name basic approach
    safe_folder_name = "".join([c for c in folder_name if c.isalnum() or c in " -_"]).strip()
    
    output_folder = BASE_DOWNLOAD_DIR
    if safe_folder_name:
        output_folder = os.path.join(BASE_DOWNLOAD_DIR, safe_folder_name)
        os.makedirs(output_folder, exist_ok=True)
    
    # Generate a simple task ID
    import uuid
    task_id = str(uuid.uuid4())
    
    # Start thread
    thread = threading.Thread(target=async_download, args=(task_id, url, download_type, output_folder))
    thread.daemon = True
    thread.start()
    
    return jsonify({
        "message": "Download started",
        "task_id": task_id,
        "folder": output_folder,
        "type": download_type
    })

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify(active_downloads)

if __name__ == '__main__':
    # Ensure ffmpeg is checked at startup
    check_ffmpeg()
    app.run(host='0.0.0.0', port=5000)
