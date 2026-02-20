import * as fs from 'fs/promises';
let main = async () => {
    let filename = 'input.txt';
    if (process.argv.length > 2 && process.argv[2] == 'test') {
        filename = 'input.test.txt';
    }
    const input = await fs.readFile(filename, { encoding: 'utf8' });
    const matrix = input.split('\n').map(line => line.split(''));
    // keys are x--y
    const memo = {};
    const getAt = (x, y) => {
        if (x < 0 || y < 0 || y >= matrix.length || x >= matrix[y].length)
            return null;
        return matrix[y][x];
    };
    const countDownAtPosition = (x, y) => {
        if (memo[`${x}--${y}`] !== undefined) {
            return memo[`${x}--${y}`];
        }
        if (getAt(x, y) == null)
            return 0;
        const next = getAt(x, y + 1);
        if (next == null) {
            memo[`${x}--${y}`] = 1;
            return 1; // reached the end
        }
        else if (next == '^') {
            const result = countDownAtPosition(x - 1, y + 1) + countDownAtPosition(x + 1, y + 1);
            memo[`${x}--${y}`] = result;
            return result;
        }
        return countDownAtPosition(x, y + 1);
    };
    let startX = 0;
    let startY = 0;
    for (let i = 0; i < matrix.length; i++) {
        let shouldLeave = false;
        for (let j = 0; j < matrix[i].length; j++) {
            if (getAt(j, i) == 'S') {
                startX = j;
                startY = i;
                shouldLeave = true;
                break;
            }
        }
        if (shouldLeave)
            break;
    }
    console.log(countDownAtPosition(startX, startY));
};
await main();
//# sourceMappingURL=p2.js.map