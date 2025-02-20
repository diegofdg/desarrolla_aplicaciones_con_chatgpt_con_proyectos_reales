const express = require("express");
const router = express.Router();
const controller = require("../controllers/postController");

router.get("/", controller.index);
router.get("/posts/new", controller.newForm);
router.post("/posts", controller.create);
router.get("/posts/:id", controller.show);
router.get("/posts/:id/edit", controller.editForm);
router.post("/posts/:id/update", controller.update);
router.post("/posts/:id/delete", controller.delete);

module.exports = router;
