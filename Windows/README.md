# 📺 TürkTV Player

Türkiye'deki resmî TV kanallarının canlı yayınlarını modern bir masaüstü arayüzünde izlemek için Python tabanlı uygulama.

## Özellikler (Planlanan)
- 🎨 Koyu temalı, modern arayüz (PyQt6)
- 📡 Resmî kanal sitelerinden entegrasyon (Provider mimarisi)
- ▶️ VLC tabanlı akıcı oynatma
- ⭐ Favoriler, arama, kategoriler
- 🛡️ DRM tespiti ve kullanıcı bilgilendirmesi

## Kurulum
1. VLC'yi sisteminize kurun.
2. Sanal ortam oluşturup bağımlılıkları yükleyin:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
