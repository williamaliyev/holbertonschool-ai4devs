// Return the total price of all items in a cart.
function cartTotal(cart) {
  let total = 0;
  for (const item of cart) {
    total += item.price * item.quantity;
  }
  return total;

const cart = [
  { name: "pen", price: 2, quantity: 3 },
  { name: "book", price: 10, quantity: 1 },
];

console.log(cartTotal(cart)); // expected: 16
