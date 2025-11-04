#!/bin/bash

API_KEY_SECRET="peerconnectc2c_default_secret"
PEERCONNECT_URL="http://localhost:8080/api/v1/join"

curl $PEERCONNECT_URL \
    --header "authorization: $API_KEY_SECRET" \
    --header "Content-Type: application/json" \
    --data '{"room":"test","name":"peerconnectc2c"}' \
    --request POST