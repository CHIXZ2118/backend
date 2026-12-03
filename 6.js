const express=require("express");
const app=express();
app.use(express.json());
const logger=(req,res,next)=>{
    console.log("Method:",req.method);
    console.log("URL:",req.url);
    next();
};
app.use(logger);
const products=[
    {
        id:1,
        name:"laptop",
        price:50000
    },
    {
        id:2,
        name:"keyboard",
        price:3000
    }
];
app.post("/products",(req,res)=>{
    const{name,price}=req.body;
    if(!name || name.trim()===""){
        return res.status(400).json({
            message:"product name cannot be empty"
        });
    }
    if(price===undefined || price<=0){
        return res.status(400).json({
            message:"price must be greater than 0"
        });
    }
    const product={
        id:products.length+1,
        name:name,
        price:price
    };
    products.push(product);
    res.status(201).json({
        message:"product added successfully",
        product:product
    });
});
app.get("/products",(req,res)=>{
    res.json(products);
});
app.listen(3000,()=>{
    console.log("server running on http://localhost:3000");
});
