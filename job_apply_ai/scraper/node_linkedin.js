const linkedin = require('linkedin-jobs-api');

// Parse command line arguments
const args = process.argv.slice(2);
const keyword = args[0] || '';
const location = args[1] || '';
const limit = args[2] || '10';
const dateSince = args[3] || 'pastMonth';
const jobType = args[4] || '';
const remoteFilter = args[5] || '';
const experienceLevel = args[6] || '';

const queryOptions = {
    keyword: keyword,
    location: location,
    dateSince: dateSince,
    jobType: jobType,
    remoteFilter: remoteFilter,
    experienceLevel: experienceLevel,
    limit: limit,
    sortBy: 'recent'
};

linkedin.query(queryOptions).then(response => {
    // response is an array of job objects: { position, company, location, date, jobUrl }
    console.log(JSON.stringify(response));
}).catch(error => {
    console.error(JSON.stringify({ error: error.toString() }));
});
