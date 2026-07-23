# Futbol Texmini - Sürətli Başlama Bələdçisi

## 📋 Tələblər

- Python 3.8+
- pip
- Git

## 🚀 Quraşdırma

### 1. Repositoriyi klonla
```bash
git clone https://github.com/hesabbpremium510-blip/futboltexmini.git
cd futboltexmini
```

### 2. Virtual mühit yarat
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ya da
venv\Scripts\activate  # Windows
```

### 3. Asılılıqları quraşdır
```bash
pip install -r backend/requirements.txt
```

### 4. .env faylını konfigürə et
```bash
cp .env.example .env
# .env faylını öz API açarlarınız ilə düzəlt
```

### 5. Tətbiqini çalıştır
```bash
python backend/app.py
```

Tətbiq `http://localhost:5000` adresində işləyəcəkdir.

## 🔗 API Endpointləri

### Futbol
- `GET /api/football/leagues` - Futbol liqaları
- `GET /api/football/standings/<league_id>` - Liqanın cədvəli
- `POST /api/football/comparison` - Komanda müqayisəsi
- `GET /api/football/team/<name>/strength` - Komanda güclülüyü

### Tennis
- `GET /api/tennis/tournaments` - Tennis turnirləri
- `GET /api/tennis/rankings` - Dünya rəngləmələri

### Basketbol
- `GET /api/basketball/nba/standings` - NBA cədvəli

### Voleybol
- `GET /api/volleyball/world-rankings` - Dünya rəngləmələri

### Analitika
- `POST /api/analytics/trend` - Trend analizi
- `GET /api/analytics/form/<team>` - Komanda forması

## 📊 Nümunə API İstəyi

```bash
# Futbol liqaları əldə et
curl http://localhost:5000/api/football/leagues

# Trend analizi
curl -X POST http://localhost:5000/api/analytics/trend \
  -H "Content-Type: application/json" \
  -d '{"values": [1.5, 1.8, 2.1, 1.9, 2.3, 2.5]}'

# Sistem sağlığı yoxla
curl http://localhost:5000/health
```

## 📚 Məlumatlar Haqqında

Platform aşağıdakı açıq mənbələrdən məlumat çəkir:
- **Futbol**: football-data.org, ESPN, FlashScore
- **Tennis**: Tennis Explorer, ATP Tour, WTA
- **Basketbol**: NBA.com, EuroLeague
- **Voleybol**: FIVB.org, ESPN

## 🔐 Qanun Uyğunluğu

Bu platforma **müəyyən təhsil və tədqiqat məqsədləri** üçün dizayn edilmişdir.
- Ümumi statistika analizi
- Trend tədqiqatı
- Komanda performansı araştırması
- Müqayisəli analiz

## 🤝 Töhfə

Əgər yaxşılaştırmalar təklif etmək istəyirsinizsə, lütfən pull request açın!

## 📝 Lisenziya

MIT License - Ümumi istifadə üçün azad

---

**Suallarınız var mı?** İssue açın və bizimlə əlaqə saxlayın! 🚀
