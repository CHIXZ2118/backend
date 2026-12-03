const express = require("express");
const app = express();

app.use(express.json());

// Custom logger middleware
const logger = (req, res, next) => {
  console.log("Method:", req.method);
  console.log("URL:", req.url);
  next();
};
app.use(logger);

const products = [
  {
    id: 1,
    name: "Laptop",
    price: 50000,
  },
  {
    id: 2,
    name: "Keyboard",
    price: 1200,
  },
];

// Add a new product
app.post("/products", (req, res) => {
  const { name, price } = req.body || {};

  // Ensure name is a valid string before calling .trim()
  if (typeof name !== "string" || name.trim() === "") {
    return res.status(400).json({
      message: "Product name must be a non-empty string",
    });
  }

  // Ensure price is a valid number greater than 0
  if (typeof price !== "number" || Number.isNaN(price) || price <= 0) {
    return res.status(400).json({
      message: "Price must be a valid number greater than 0",
    });
  }

  const product = {
    id: products.length > 0 ? Math.max(...products.map((p) => p.id)) + 1 : 1,
    name: name.trim(),
    price,
  };

  products.push(product);

  res.status(201).json({
    message: "Product added successfully",
    product,
  });
});

// Get all products
app.get("/products", (req, res) => {
  res.json(products);
});

app.listen(3000, () => {
  console.log("Server running on http://localhost:3000");
});