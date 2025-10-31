# Lab 3

## Team Members
- Rafael Wang (USC ID: 6189106477)

## Lab Question Answers

Question 1: Why are RESTful APIs scalable?
RESTful APIs are scalable because the REST architecture optimizes how the server and the client interact. For example, statelessness means the server does not retain client information, eliminating server load. Caching decreases the number of interactions between the server and client. These features all allow RESTful APIs to be scalable.

Question 2: According to the definition of "resources" provided in the AWS article above, What are the resources the mail server is providing to clients?
The resources that the mail server provides to the clients are the JSON objects, which include information on the particular mail entries requested by the client, the status of whether or not an entry was successfully deleted, or the mail ID.

Question 3: What is one common REST Method not used in our mail server? How could we extend our mail server to use this method?
One REST Method not used in our server is PUT. We could extend the mail server to use this method by having a route for PUT that lets the client make modifications to a specific mail entry without creating redundant resources each time they want to make a change.

Question 4: Why are API keys used for many RESTful APIs? What purpose do they serve? Make sure to cite any online resources you use to answer this question!
API keys are often used for RESTful APIs because they are a way for authentication. Because the key is a uniquely generated value, the server will be able to know the client's identity based on this key and will require the client to verify itself using it. The purpose API keys serve is that they force clients to prove their identity so that servers can gain trust before letting the clients access resources, or in the weather.py example, one purpose is to prevent clients from accessing resources when they have exceeded the monthly quota.
Sources: https://aws.amazon.com/what-is/restful-api/ and https://www.weatherapi.com/docs/