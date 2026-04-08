from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app) # 拡張機能からのアクセスを許可する設定

@app.route('/download', methods=['POST'])
def get_video_url():
    data = request.json
    video_url = data.get('url')
    
    ydl_opts = {
        'format': 'best', # 最高画質
        'quiet': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            download_url = info.get('url')
            return jsonify({"success": True, "download_url": download_url})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)