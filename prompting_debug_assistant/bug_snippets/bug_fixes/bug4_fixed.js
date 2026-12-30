function highestTemperature(temps) {
  let highest = temps[0];
  for (const temp of temps) {
    if (temp > highest) {
      highest = temp;
    }
  }
  return highest;
}

console.log(highestTemperature([12, 25, 18])); // expected: 25
console.log(highestTemperature([-8, -3, -15])); // expected: -3
