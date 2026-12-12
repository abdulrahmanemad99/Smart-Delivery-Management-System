# Smart Delivery Management System

## About the Project

This is my Python project for an Object-Oriented Programming (OOP) assignment. It is a simple console program for adding and managing delivery shipments.

## Classes

- **DeliverAddress** stores the street, city, and building number.
- **Shipment** is the parent class. It stores the common shipment information and calculates the basic delivery cost.
- **StandardShipment** uses the basic shipment cost.
- **ExpressShipment** adds an extra fee.
- **InternationalShipment** stores the destination country and customs fee.
- **DeliveryCenter** stores and manages the shipments.

## Main Features

- Enter the delivery center name.
- Add one standard, one express, and one international shipment.
- Check that descriptions, weights, fees, addresses, and destination countries have valid values.
- Calculate the estimated cost:
  - Standard: delivery fee + (weight × 5)
  - Express: delivery fee + (weight × 5) + extra fee
  - International: delivery fee + (weight × 5) + customs fee
- Store up to 20 shipments in a delivery center.
- Print all shipments and access them using an index.
- Search for a shipment using its tracking code.
- Remove a shipment using its tracking code and print the remaining shipments.

The shipment classes use inheritance from `Shipment`. They also override the cost and print methods when they need to include details for their shipment type.

## How to Run

1. Download the Python file.
2. Open it in PyCharm or another Python editor.
3. Run the file.
4. Enter the requested center and shipment information in the console.

## Tools Used

- Python
- PyCharm
