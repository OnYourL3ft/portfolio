// Controllers for the Shirts Collection

import 'dotenv/config';
import express from 'express';
import * as shirts from './shirts-model.mjs';

const PORT = process.env.PORT;
const app = express();
app.use(express.json());  // REST needs JSON MIME type.


// CREATE controller ******************************************
app.post ('/shirts', (req,res) => { 
    shirts.createShirt(
        req.body.name,  
        req.body.event,
        req.body.releaseDate,
        req.body.qtyReleased
        )
        .then(shirt => {
            console.log(`"${shirt.name}" was added to the collection.`);
            res.status(201).json(shirt);
        })
        .catch(error => {
            console.log(error);
            res.status(400).json({ Error: 'The shirt could not be added. Please check the entry and try again.' });
        });
});


// RETRIEVE controller ****************************************************
app.get('/shirts', (req, res) => {
    shirts.retrieveShirts()
        .then(shirts => { 
            if (shirts !== null) {
                console.log(`All RSVLTS shirts were retrieved from the collection.`);
                res.json(shirts);
            } else {
                res.status(404).json({ Error: 'Unable to find the requested data. The shirt may have been deleted or moved. Please check the URL and try again.' });
            }         
         })
        .catch(error => {
            console.log(error);
            res.status(400).json({ Error: 'The shirts could not be loaded. Please check the URL and try again.' });
        });
});


// RETRIEVE by ID controller
app.get('/shirts/:_id', (req, res) => {
    shirts.retrieveShirtByID(req.params._id)
    .then(shirt => { 
        if (shirt !== null) {
            console.log(`"${shirt.name}" was retrieved, based on its ID.`);
            res.json(shirt);
        } else {
            res.status(404).json({ Error: 'Unable to find the requested shirt. Please check the URL and try again.' });
        }         
     })
    .catch(error => {
        console.log(error);
        res.status(400).json({ Error: 'The shirt could not be retrieved. Please try again.' });
    });

});


// UPDATE controller ************************************
app.put('/shirts/:_id', (req, res) => {
    shirts.updateShirt(
        req.params._id, 
        req.body.name,  
        req.body.event,
        req.body.releaseDate,
        req.body.qtyReleased
    )
    .then(shirt => {
        console.log(`"${shirt.name}" was updated.`);
        res.json(shirt);
    })
    .catch(error => {
        console.log(error);
        res.status(400).json({ Error: 'The shirt could not be updated. Please check the ID and try again.' });
    });
});


// DELETE Controller ******************************
app.delete('/shirts/:_id', (req, res) => {
    shirts.deleteShirtById(req.params._id)
        .then(deletedCount => {
            if (deletedCount === 1) {
                console.log(`Based on its ID, ${deletedCount} shirt was deleted.`);
                res.status(200).send({ Success: 'The shirt database was successfully updated.' });
            } else {
                res.status(404).json({ Error: 'The shirt could not be located in the database. Please check the ID and try again.' });
            }
        })
        .catch(error => {
            console.error(error);
            res.send({ Error: 'This shirt could not be deleted. It does not exist in the database. Please try again.' });
        });
});


app.listen(PORT, () => {
    console.log(`Server listening on port ${PORT}...`);
});