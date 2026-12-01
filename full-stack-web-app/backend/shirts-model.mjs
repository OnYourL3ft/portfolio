// Models for the Shirt Collection

// Import dependencies.
import mongoose from 'mongoose';
import 'dotenv/config';

// Connect based on the .env file parameters.
mongoose.connect(
    process.env.MONGODB_CONNECT_STRING,
    { useNewUrlParser: true }
);
const db = mongoose.connection;

// Confirm that the database has connected and print a message in the console.
db.once("open", (err) => {
    if(err){
        res.status(500).json({ Error: 'Unable to connect to the RSVLTS shirts database.' });
    } else  {
        console.log('Success: Connected to the RSVLTS shirts database.');
    }
});

// SCHEMA: Define the collection's schema.
const shirtSchema = mongoose.Schema({
	name:           { type: String, required: true },
	event:          { type: String, required: true },
    releaseDate:    { type: Date, required: true, default: Date.now() },
    qtyReleased:    { type: Number, required: true}
});

// Compile the model from the schema 
// by defining the collection name "shirts".
const shirts = mongoose.model('Shirts', shirtSchema);


// CREATE model *****************************************
const createShirt = async (name, event, date, quantity) => {
    const shirt = new shirts({ 
        name: name,  
        event: event,
        releaseDate: date,
        qtyReleased: quantity 
    });
    return shirt.save();
}


// RETRIEVE model *****************************************
// Retrieve all documents and return a promise.
const retrieveShirts = async () => {
    const query = shirts.find();
    return query.exec();
}

// RETRIEVE by ID
const retrieveShirtByID = async (_id) => {
    const query = shirts.findById({_id: _id});
    return query.exec();
}

// DELETE model based on _id  *****************************************
const deleteShirtById = async (_id) => {
    const result = await shirts.deleteOne({_id: _id});
    return result.deletedCount;
};


// UPDATE model *****************************************************
const updateShirt = async (_id, name, event, date, quantity) => {
    const result = await shirts.replaceOne({_id: _id }, {
        name: name,
        event: event,
        releaseDate: date,
        qtyReleased: quantity
    });
    return { 
        _id: _id, 
        name: name,
        event: event,
        releaseDate: date,
        qtyReleased: quantity
    }
}

// EXPORT the variables for use in the controller file.
export { createShirt, retrieveShirts, retrieveShirtByID, updateShirt, deleteShirtById }