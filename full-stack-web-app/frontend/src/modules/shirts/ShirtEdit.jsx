import React, { useState } from 'react';
import { useNavigate } from "react-router-dom";

export const ShirtEdit = ( { shirtToEdit } ) => {

    const [name, setName]               =   useState(shirtToEdit.name);
    const [event, setEvent]             =   useState(shirtToEdit.event);
    const [releaseDate, setReleaseDate] =   useState(shirtToEdit.releaseDate.slice(0,10));
    const [qtyReleased, setQtyReleased] =   useState(shirtToEdit.qtyReleased);

    const nav = useNavigate();

    const editShirt = async (e) => {
        e.preventDefault();
        const response = await fetch(`/shirts/${shirtToEdit._id}`, {
            method: 'PUT',
            body: JSON.stringify({ 
                name: name, 
                event: event, 
                releaseDate: releaseDate,
                qtyReleased: qtyReleased
            }),
            headers: {'Content-Type': 'application/json',},
        });

        if (response.status === 200) {
            alert(`Your edit was successful.`);
        } else {
            const errMessage = await response.json();
            alert(`Unable to update shirt data. ${response.status}. ${errMessage.Error}`);
        }
        nav("/ShirtPage");
    }

    return (
        <>
        <h2>Edit a Shirt</h2>
        <article>
            <h3>You may edit shirt entries in the database.</h3>
            <p>Make edits to shirt names, release event, release date, and/or number of shirts released. </p>
            <form id="">
            <table id="shirts">
                <caption>Edit this Shirt: </caption>
                <thead>
                    <tr> 
                        <th>Name</th>
                        <th>Event</th>
                        <th>Release Date</th>
                        <th>Release Quantity</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><label htmlFor="name"> </label>
                            <input 
                                type="text"
                                placeholder="Name of the Shirt."
                                value={name}
                                onChange={e => setName(e.target.value)}
                                id="name"
                            />
                        </td>

                        <td><label htmlFor="event"></label>
                            <input 
                                type="text"
                                placeholder="Event where the shirt was released."
                                value={event}
                                onChange={e => setEvent(e.target.value)}
                                id="event"
                            />
                        </td>

                        <td><label htmlFor="releaseDate"></label>
                            <input 
                                type="Date"
                                value={releaseDate}
                                placeholder="Release Date"
                                onChange={e => setReleaseDate(e.target.value)}
                                id="releaseDate"
                            />
                        </td>

                        <td><label htmlFor="qtyReleased"></label>
                            <input 
                                type="number"
                                min="1"
                                placeholder="Number of shirts released."
                                value={qtyReleased}
                                onChange={e => setQtyReleased(e.target.value)}
                                id="qtyReleased"
                            />
                        </td>

                        <td>
                            <label htmlFor="submit">Edit Shirt</label>
                            <button
                                type="submit"
                                onClick={editShirt}
                                id="submit"
                                >Save Edit</button>
                        </td>
                    </tr>
                </tbody>
            </table>
            </form>
        </article>
        </>
    );
}

export default ShirtEdit;