const express = require("express");
const path = require("path");
const postRoutes = require("./routes/postRoutes");
const expressLayouts = require("express-ejs-layouts");

const app = express();
app.use(expressLayouts);
app.set("layout", "layout");

app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));

app.use(express.urlencoded({ extended: true }));

app.use("/", postRoutes);

app.listen(3000, () => {
  console.log("Blog corriendo en http://localhost:3000");
});
