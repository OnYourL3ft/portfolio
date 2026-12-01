import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';


export const ShirtAdd = () => {

    const [name, setName]   =               useState("");
    const [event, setEvent] =               useState("");
    const [releaseDate, setReleaseDate] =   useState("");
    const [qtyReleased, setQtyReleased] =   useState("");

    const nav = useNavigate();

    const addShirt = async (e) => {
        e.preventDefault();
        const newShirt = { name, event, releaseDate, qtyReleased};
        const response = await fetch('/shirts', {
            method: 'POST',
            body:   JSON.stringify(newShirt),
            headers: {
                'Content-Type': 'application/json',
            },
        });
        if (response.status === 201) {
            alert(`The shirt was added to the database.`);
            nav("/ShirtPage");
        } else {
            alert(`Unable to add the shirt to the database. = ${response.status}`);
        }
        nav("/ShirtPage");
    };

    return (
        <>
        <h2>Add a Shirt</h2>
        <article>
            <h3>If a shirt does not currently exist in the database, you may add it!</h3>
            <p>Use the fields below to enter a new shirt. </p>
            <form id="" onSubmit={addShirt} >
            <table id="shirts">
                <caption>What shirt would you like to add?</caption>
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
                                required
                                placeholder="Name of the Shirt."
                                value={name}
                                onChange={e => setName(e.target.value)}
                                id="name"
                            />
                        </td>

                        <td><label htmlFor="event"></label>
                            <input 
                                type="text"
                                required
                                placeholder="Event the shirt was released."
                                value={event}
                                onChange={e => setEvent(e.target.value)}
                                id="event"
                            />
                        </td>

                        <td><label htmlFor="releaseDate"></label>
                            <input 
                                type="Date"
                                required
                                placeholder="Release Date"
                                value={releaseDate}
                                onChange={e => setReleaseDate(e.target.value)}
                                id="releaseDate"
                            />
                        </td>

                        <td className="qty"><label htmlFor="qtyReleased"></label>
                            <input 
                                type="number"
                                required
                                placeholder="Qty of shirts released."
                                value={qtyReleased}
                                onChange={e => setQtyReleased(e.target.value)}
                                id="qtyReleased"
                            />
                        </td>

                        <td>
                            <label htmlFor="submit">Add Shirt</label>
                            <button
                                type="submit"
                                onClick={addShirt}
                                id="submit"
                                >Add</button>
                        </td>
                    </tr>
                </tbody>
            </table>
            </form>
        </article>
        </>
    );
}

export default ShirtAdd;
