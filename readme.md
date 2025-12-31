
# Promotion Rule Engine

Welcome to the **Promotion Rule Engine** project! 🎯

This app allows you to create and evaluate promotional rules dynamically based on flexible conditions. Whether you're running a game or managing an e-commerce platform, this engine can help personalize offers to your users with ease.

## 🔧 Features
- Define custom promotion rules in JSON format
- Match user data dynamically against conditions
- Simple and extendable structure using Python and Flask
- Easy testing through Postman or any REST client

## 🚀 How to Run

1. **Clone or Extract the project**  
   If you're starting from a ZIP file, just unzip it to your local machine.

2. **Navigate to the project directory**
   ```bash
   cd promotion_rule_engine
   ```

3. **(Optional) Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Flask app**
   ```bash
   python app.py
   ```

6. **Access the API**
   - Open your browser or Postman: [http://127.0.0.1:5000](http://127.0.0.1:5000)
   - Use endpoints like `/add_rule` and `/check_promotion`.

## 📫 Sample JSON Rule Format
```json
{
    "rule_id": "bonus_100",
    "conditions": [
        {"field": "score", "operator": ">", "value": 1000},
        {"field": "level", "operator": "==", "value": 5}
    ]
}
```

## 🧪 Testing Tips
- Use Postman to `POST` data to `/add_rule` and `/check_promotion`
- Add as many rules as you'd like to test multiple use cases

## 🤝 Contributing
Pull requests are welcome! If you'd like to add new operators, improve the engine, or integrate a DB layer, feel free to fork and enhance.

## 🧠 Author
Built with ❤️ by [Manoj MK]

---

Enjoy building smart promotions! 🎁
