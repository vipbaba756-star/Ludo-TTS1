RENDER PAR DEPLOY (5 min):
1. GitHub par naya repo banao, ye 3 file (app.py, requirements.txt, README) upload karo.
2. Render.com > New > Web Service > repo chuno.
3. Build Command:  pip install -r requirements.txt
   Start Command:  gunicorn app:app --timeout 60
4. Deploy hone ke baad browser me kholo:
   https://TERA-NAAM.onrender.com/tts?text=namaste&voice=hi-IN-MadhurNeural
   Audio baje to server theek hai.
5. Game ke Settings me wahi URL (bina /tts) daalo aur Test Aawaz dabao.
