const express=require('express');
const app=express();
app.use(express.json());
const products=[
    {
        id:1,
        name:"mouse",
        price:500
    },
    {
        id:2,
        name:"lap",
        price:500000
    }
];
app.get("/products", (req, res) => {
    res.json(products);
});
app.post("/products",(req,res)=>{
    const {name,price}=req.body;
    const product={
        id: products.lenght + 1,
        name:name,
        price:price
    };
    products.push(product);

    res.status(201).json({
        message:"product added successfully",
        product:product
    });
});
app.listen(3000,()=>{
    console.log("Server running on http://localhost:3000")
});
