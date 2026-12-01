import OrderQuantity from './OrderQuantity.jsx'

function OrderRow({product}) {
    return (
        <tr>
            <td>{product.company}</td>
            <td>{product.product}</td>
            <td class="orderPrice">{product.price.toLocaleString('en-US', {style: 'currency', currency: 'USD', minimumFractionDigits: 2})}</td>
            <td class="orderQuantity"><OrderQuantity product={product}/></td>
        </tr>
    );
}

export default OrderRow;