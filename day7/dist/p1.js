import * as fs from 'fs/promises';
let main = async () => {
    let filename = 'input.txt';
    if (process.argv.length > 2 && process.argv[2] == 'test') {
        filename = 'input.test.txt';
    }
    const input = await fs.readFile(filename, { encoding: 'utf8' });
    let spills = [];
    let spillcount = 0;
    input.split('\n').forEach(line => {
        let lineStr = '';
        for (let i = 0; i < line.length; i++) {
            if (i == 8) {
                // console.log(spills.includes(i).toString() + ' ' + (line[i] == '^').toString())
            }
            if (line[i] == 'S') {
                spills.push(i);
            }
            else if (spills.includes(i) && line[i] == '^') {
                spillcount++;
                const loc = spills.indexOf(i);
                ;
                spills.splice(loc, 1);
                if (i - 1 >= 0 && !spills.includes(i - 1)) {
                    spills.push(i - 1);
                }
                if (i + 1 < line.length && !spills.includes(i + 1)) {
                    spills.push(i + 1);
                }
            }
            if (spills.includes(i)) {
                lineStr += '|';
            }
            else {
                lineStr += line[i];
            }
        }
        console.log(lineStr);
    });
    console.log(spillcount);
};
await main();
//# sourceMappingURL=p1.js.map