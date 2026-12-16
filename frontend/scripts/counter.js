
 // Plan: After creating the DB and Python function (which will run in AWS Lambda)
 // to update the visiter count this script will trigger the 
 // function and then update the counter on the page with the new value returned by the lambda function.
fetch('https://js54xfizp5.execute-api.us-east-1.amazonaws.com/Prod/updaterm')
    .then(response=>response.json())
    .then(data=>{
        document.querySelector('#visitCounter').textContent="Page visits: "+data.visits
    })
    .catch(error=>{document.querySelector('#visitCounter').textContent="Page visits: --"})
