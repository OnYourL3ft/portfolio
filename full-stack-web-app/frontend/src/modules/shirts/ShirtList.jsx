import React from 'react';
import Shirt from './Shirt';

function ShirtList ({ shirts, onDelete, onEdit }) {
    return (
        <table id="shirts">
            <caption> View, add, and edit shirts.</caption>
            <thead>
                <tr>
                    <th>Shirt Name</th>
                    <th>Release Event</th>
                    <th>Release Date</th>
                    <th>Quantity Released</th>
                    <th>Delete</th>
                    <th>Edit</th>
                </tr>
            </thead>
            <tbody>
                {shirts.map((shirt, i) =>
                <Shirt
                    shirt={shirt}
                    key={i}
                    onDelete={onDelete}
                    onEdit={onEdit}
                />)}
            </tbody>
        </table>
    );
}

export default ShirtList;