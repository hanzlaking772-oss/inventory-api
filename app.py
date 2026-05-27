from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/forecast', methods=['POST'])
def forecast():
    data = request.get_json()

    product_id    = data.get('product_id', 'N/A')
    product_name  = data.get('product_name', 'Unknown')
    current_stock = float(data.get('current_stock', 0))
    lead_time     = float(data.get('lead_time_days', 7))
    avg_daily     = float(data.get('daily_sales_avg', 1))

    if avg_daily > 0:
        days_left = current_stock / avg_daily
    else:
        days_left = 999

    safety_stock  = avg_daily * 10
    reorder_point = (avg_daily * lead_time) + safety_stock
    order_qty     = max(0, (avg_daily * 30) - current_stock + safety_stock)

    if days_left <= lead_time:
        alert = "CRITICAL"
    elif days_left <= lead_time * 1.5:
        alert = "WARNING"
    elif current_stock > avg_daily * 60:
        alert = "OVERSTOCK"
    else:
        alert = "OK"

    return jsonify({
        "product_id"          : product_id,
        "product_name"        : product_name,
        "days_until_stockout" : round(days_left, 1),
        "suggested_order_qty" : round(order_qty, 0),
        "alert_level"         : alert,
        "reorder_point"       : round(reorder_point, 0)
    })

@app.route('/')
def home():
    return "Forecasting API is running!"
