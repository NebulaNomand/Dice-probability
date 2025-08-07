import React, { useState } from 'react';

// A minimal React app to calculate dice roll probability
const App = () => {
  const [numRolls, setNumRolls] = useState(1);

  // Calculate the probability of rolling a six 'n' times
  const probability = Math.pow(1 / 6, numRolls);

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h3>Dice Probability Calculator</h3>
      <label htmlFor="rolls">Number of Rolls: </label>
      <input
        id="rolls"
        type="number"
        value={numRolls}
        onChange={(e) => {
          const value = parseInt(e.target.value, 10);
          setNumRolls(value > 0 ? value : 1);
        }}
        min="1"
      />
      {numRolls > 0 && (
        <p>
          Probability of rolling a six {numRolls} time(s): {probability}
        </p>
      )}
    </div>
  );
};

export default App;
