
 // Plan: After creating the DB and Python function (which will run in AWS Lambda)
 // to update the visitor count this script will trigger the 
 // function and then update the counter on the page with the new value returned by the lambda function.
fetch('https://js54xfizp5.execute-api.us-east-1.amazonaws.com/Prod/updater')
    .then(response=>response.json())
    .then(data=>{
        document.querySelector('#visitCounter').textContent="Page visits: "+data.visits
    })
    
setInterval(queryMethod, 60000)

function queryMethod(){
    fetch('https://js54xfizp5.execute-api.us-east-1.amazonaws.com/Prod/query')
        .then(response=>response.json())
        .then(data=>{
            document.querySelector('#visitCounter').textContent="Page visits: "+data.visits
        })
}
