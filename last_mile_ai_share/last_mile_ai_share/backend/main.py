from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from shared_models import Order, Vehicle, Route
from database import db
from sample_data import create_sample_orders, create_sample_vehicles

# Create the FastAPI application
app = FastAPI(
    title="AI Last-Mile Logistics Platform",
    description="Real-time route optimization with traffic, capacity, and priority constraints",
    version="1.0.0"
)

# Enable CORS (allows frontend to call this API)
# This is like giving permission to other websites to talk to your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (fine for prototype)
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# This function runs when server starts
@app.on_event("startup")
async def startup_event():
    print("🚀 Starting AI Last-Mile Logistics Platform...")
    
    # Load sample data into database
    orders = create_sample_orders()
    vehicles = create_sample_vehicles()
    
    for order in orders:
        db.add_order(order)
    
    for vehicle in vehicles:
        db.add_vehicle(vehicle)
    
    print("✅ Sample data loaded successfully")
    print(f"📦 Total orders: {len(orders)}")
    print(f"🚚 Total vehicles: {len(vehicles)}")

# ============ BASIC ENDPOINTS ============

# Root endpoint - shows when you visit http://localhost:8000/
@app.get("/")
def read_root():
    return {
        "message": "Welcome to AI Last-Mile Logistics Platform",
        "status": "running",
        "docs": "http://localhost:8000/docs"
    }

# Health check endpoint - used to verify API is working
@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": "2026-08-17"}

# ============ ORDER ENDPOINTS ============

# Get all orders - GET http://localhost:8000/api/v1/orders
@app.get("/api/v1/orders", response_model=List[Order])
def get_all_orders():
    """
    Returns all delivery orders from database.
    Used by frontend to display orders table.
    """
    orders = db.get_all_orders()
    print(f"📦 Returning {len(orders)} orders")
    return orders

# Create a new order - POST http://localhost:8000/api/v1/orders
@app.post("/api/v1/orders")
def create_order(order: Order):
    """
    Adds a new delivery order to database.
    Frontend calls this when user clicks "Add Order" button.
    """
    db.add_order(order)
    print(f"✅ Created new order: {order.id}")
    return {
        "message": "Order created successfully",
        "order_id": order.id,
        "customer_name": order.customer_name
    }

# ============ VEHICLE ENDPOINTS ============

# Get all vehicles - GET http://localhost:8000/api/v1/vehicles
@app.get("/api/v1/vehicles", response_model=List[Vehicle])
def get_all_vehicles():
    """
    Returns all delivery vehicles from database.
    Used by frontend to show vehicle locations on map.
    """
    vehicles = db.get_all_vehicles()
    print(f"🚚 Returning {len(vehicles)} vehicles")
    return vehicles

# ============ ROUTE ENDPOINTS ============

# Get current routes - GET http://localhost:8000/api/v1/routes
@app.get("/api/v1/routes", response_model=List[Route])
def get_current_routes():
    """
    Returns optimized delivery routes.
    Initially empty, populated after calling /optimize endpoint.
    """
    routes = db.routes
    print(f"🗺️ Returning {len(routes)} routes")
    return routes

# Optimize routes - POST http://localhost:8000/api/v1/optimize
@app.post("/api/v1/optimize")
def optimize_routes():
    """
    TRIGGER ROUTE OPTIMIZATION.
    
    This is the MAIN endpoint. When called:
    1. Gets all pending orders from database
    2. Gets all available vehicles
    3. Calls Person 2's routing engine (will integrate later)
    4. Returns optimized routes
    
    For now, returns placeholder response.
    """
    print("🚀 Optimization triggered...")
    
    # Get data from database
    orders = db.get_pending_orders()
    vehicles = db.get_all_vehicles()
    
    print(f"📦 Optimizing {len(orders)} orders with {len(vehicles)} vehicles")
    
    # TODO: Integrate with Person 2's routing_engine.py
    # routes = routing_engine.solve_routes(orders, vehicles)
    # db.update_routes(routes)
    
    # Placeholder response for now
    return {
        "message": "Optimization triggered (placeholder - integrate Person 2's module)",
        "orders_count": len(orders),
        "vehicles_count": len(vehicles),
        "routes": [],
        "total_distance_km": 0,
        "total_cost": 0
    }

# Re-optimize routes - POST http://localhost:8000/api/v1/reoptimize
@app.post("/api/v1/reoptimize")
def reoptimize_routes():
    """
    Trigger dynamic re-optimization based on traffic changes.
    Calls Person 4's reoptimizer module.
    """
    print("🔄 Re-optimization triggered...")
    
    # TODO: Integrate with Person 4's reoptimizer.py
    
    return {
        "message": "Re-optimization triggered (placeholder - integrate Person 4's module)",
        "status": "pending"
    }

# ============ ANALYTICS ENDPOINT ============

# Get analytics - GET http://localhost:8000/api/v1/analytics
@app.get("/api/v1/analytics")
def get_analytics():
    """
    Returns cost and performance analytics.
    Calls Person 6's cost optimizer module.
    """
    print("📊 Analytics requested...")
    
    # TODO: Integrate with Person 6's cost_optimizer.py
    
    return {
        "message": "Analytics (placeholder - integrate Person 6's module)",
        "total_cost": 0,
        "total_distance_km": 0,
        "on_time_percentage": 0,
        "vehicle_utilization": 0,
        "savings_vs_baseline": 0
    }

# ============ DEMO ENDPOINT ============

# Traffic jam demo - POST http://localhost:8000/api/v1/demo/traffic-jam
@app.post("/api/v1/demo/traffic-jam")
def demo_traffic_jam():
    """
    For demo purposes: simulates traffic jam and re-optimizes.
    Calls Person 3's traffic simulator + Person 4's reoptimizer.
    """
    print("🚗 Traffic jam simulation triggered...")
    
    # TODO: Integrate with Person 3 and Person 4
    
    return {
        "message": "Traffic jam created (placeholder - integrate modules)",
        "affected_edges": 0,
        "new_routes": 0
    }

# ============ RUN THE SERVER ============

# This code runs when you execute: python main.py
if __name__ == "__main__":
    import uvicorn
    
    print("\n" + "="*60)
    print("🚀 Starting AI Last-Mile Logistics API Server")
    print("="*60)
    print("📍 Open browser: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("💚 Health check: http://localhost:8000/health")
    print("="*60 + "\n")
    
    # Start the server
    uvicorn.run(app, host="0.0.0.0", port=8000)