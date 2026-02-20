import * as fs from 'fs/promises';
const LOOPS = 10;
const stringVector = (v) => {
    return `${v.x},${v.y},${v.z}`;
};
const main = async () => {
    let filename = 'input.txt';
    if (process.argv.length > 2 && process.argv[2] == 'test') {
        filename = 'input.test.txt';
    }
    const input = await fs.readFile(filename, { encoding: 'utf8' });
    const lines = input.replaceAll('\r', '').split('\n');
    lines.pop();
    const vectors = lines.map(line => {
        const split = line.split(',');
        return {
            x: Number.parseInt(split[0]),
            y: Number.parseInt(split[1]),
            z: Number.parseInt(split[2]),
        };
    });
    console.log(vectors);
    const vectorDistanceMemo = {};
    const vectorDistance = (firstID, secondID) => {
        if (firstID > secondID)
            return vectorDistance(secondID, firstID);
        if (vectorDistanceMemo[`${firstID}-${secondID}`]) {
            return vectorDistanceMemo[`${firstID}-${secondID}`];
        }
        let v1 = vectors[firstID];
        let v2 = vectors[secondID];
        const diffX = v1.x - v2.x;
        const diffY = v1.y - v2.y;
        const diffZ = v1.z - v2.z;
        const result = Math.sqrt(diffX * diffX + diffY * diffY + diffZ * diffZ);
        if (isNaN(result)) {
            console.error(`ERROR: Nan x:${diffX}, y:${diffY}, z:${diffZ} Pre-Total: ${diffX * diffX + diffY * diffY + diffZ * diffZ}`);
        }
        vectorDistanceMemo[`${firstID}-${secondID}`] = result;
        return result;
    };
    for (let i = 0; i < vectors.length - 1; i++) {
        for (let j = i + 1; j < vectors.length; j++) {
            vectorDistance(i, j);
        }
    }
    const circuits = [];
    // console.log(vectorDistanceMemo)
    const closest = Object.keys(vectorDistanceMemo).sort((a, b) => vectorDistanceMemo[a] - vectorDistanceMemo[b]).slice(0, LOOPS);
    // console.log(closest);
    closest.forEach(key => {
        const [idA, idB] = key.split('-').map(v => Number.parseInt(v));
        console.log(`${stringVector(vectors[idA])} - ${stringVector(vectors[idB])} => ${vectorDistanceMemo[key]}`);
    });
    closest.forEach(key => {
        const [idA, idB] = key.split('-').map(v => Number.parseInt(v));
        // console.log(`${stringVector(vectors[idA!]!)} - ${stringVector(vectors[idB!]!)} => ${vectorDistanceMemo[key]}`);
        let foundCircuit = false;
        for (let circuitIndex = 0; circuitIndex < circuits.length; circuitIndex++) {
            if (circuits[circuitIndex].includes(idA)) {
                if (!circuits[circuitIndex].includes(idB))
                    circuits[circuitIndex].push(idB);
                foundCircuit = true;
                break;
            }
            else if (circuits[circuitIndex].includes(idB)) {
                if (!circuits[circuitIndex].includes(idA))
                    circuits[circuitIndex].push(idA);
                foundCircuit = true;
                break;
            }
        }
        if (!foundCircuit) {
            circuits.push([idA, idB]);
        }
        console.log(circuits);
    });
};
await main();
//# sourceMappingURL=p1.js.map