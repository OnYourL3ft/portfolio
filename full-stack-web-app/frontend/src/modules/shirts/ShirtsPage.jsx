import { React, useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

import ShirtList from './ShirtList';
import { Link } from 'react-router-dom';
import { FaTshirt } from "react-icons/fa";


function ShirtsPage({setShirt}){
    // Use navigate for redirection
    const redirect = useNavigate();

    // use state to bring in data
    const [shirts, setShirts] = useState([])

    // retrieve the list of shirts
    const loadShirts = async () => {
        const response = await fetch('/shirts');
        const shirts = await response.json();
        setShirts(shirts);
    }

    //update a single shirt
    const onEditShirt = async shirt => {
        setShirt(shirt);
        redirect("/update");
    }

    //delete a single shirt
    const onDeleteShirt = async _id => {
        const response = await fetch(`/shirts/${_id}`, {method: 'DELETE'});
        if (response.status === 200) {
            const getResponse = await fetch('/shirts');
            const shirts = await getResponse.json();
            setShirts(shirts);
        } else {
            console.error(`Shirt could not be deleted. = ${_id}, status code = ${response.status}`)
        }
    }

    //load all shirts
    useEffect(() => {
        loadShirts();
    }, []);


    return (
        <>
            <h2>List of Shirts</h2>
            <article>
                <h4>This is a list of exclusive shirts released by the RSVLTS company. You can view, add, delete, or modify entries as needed.</h4>
                <Link to="/create" id="createShirt" >Add Shirt</Link>
                <i><FaTshirt/></i>
                <ShirtList
                    shirts={shirts}
                    onEdit={onEditShirt}
                    onDelete={onDeleteShirt}
                />
            </article>
        </>
    );
}
export default ShirtsPage;