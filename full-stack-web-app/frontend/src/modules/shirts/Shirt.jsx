import React from 'react';
// change ICONS and check delete function
import { MdDeleteForever, MdEdit } from 'react-icons/md';
import { GrEdit } from "react-icons/gr";
import { RiDeleteBin6Line } from "react-icons/ri";

function Shirt({ shirt, onEdit, onDelete}) {
    return (
        <tr>
            <td>{shirt.name}</td>
            <td>{shirt.event}</td>
            <td>{shirt.releaseDate.slice(0,10)}</td>
            <td>{shirt.qtyReleased}</td>
            <td><i><RiDeleteBin6Line onClick={() => onDelete(shirt._id)}/></i></td>
            <td><i><GrEdit onClick={() => onEdit(shirt)} /></i></td>
        </tr>
    );
}

export default Shirt;