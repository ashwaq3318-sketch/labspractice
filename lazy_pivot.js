function processDataInChunks(data, chunkSize, callback) {
    let index = 0;

    function processChunk() {
        const chunk = data.slice(index, index + chunkSize);
        chunk.forEach(item => callback(item));
        index += chunkSize;

        if (index < data.length) {
            setTimeout(processChunk, 0);
        } else {
            console.log("All data processed without freezing!");
        }
    }

    processChunk();
}

const bigData = Array.from({ length: 100000 }, (_, i) => ({
    id: i,
    value: Math.random() * 1000,
    label: "Stock-" + i
}));

console.log("Starting data processing...");
console.log("Dashboard will NOT freeze now!");

let processed = 0;
processDataInChunks(bigData, 1000, (item) => {
    processed++;
    if (processed % 10000 === 0) {
        console.log("Processed " + processed + " rows...");
    }
});
