import products from '../data/products.js';
import OrderRow from './OrderRow.jsx';

function OrderPage({products}){
    return (
        <>
            <h2>Order</h2>
            <article>
                <h3>You may place an order for pet products below.</h3>
                <p>There is a maximum quantity of 10 per item. </p>
                <table id="order">
                    <caption>Current Products</caption>
                    <thead>
                        <tr>
                            <th>Company</th>
                            <th>Product</th>
                            <th>Price</th>
                            <th>Quantity</th>
                        </tr>
                    </thead>
                    <tbody>
                        {products.map((product, i) =>
                            <OrderRow
                                product={product}
                                key={i}
                            />)}
                    </tbody>
                    {/*<tfoot>
                        <tr>
                            <th colSpan="4">Running Total</th>
                        </tr>
                    </tfoot>*/}
                </table>
            </article>
        </>
    )
}
export default OrderPage;