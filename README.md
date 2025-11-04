# PeerConnectC2C

A WebRTC-based peer-to-peer video calling application that enables real-time cam-to-cam communication with end-to-end encryption.

## Overview

PeerConnectC2C is a browser-based video conferencing solution built on WebRTC technology. It provides secure, direct peer-to-peer connections for video calls without requiring user registration or account creation.

## Features

- Real-time video and audio communication
- Screen sharing capabilities
- End-to-end encryption
- No registration required
- Mobile responsive design
- RESTful API for integration
- Docker support for deployment
- Customizable STUN/TURN server configuration

## Prerequisites

- Node.js (version 18 or higher)
- npm or yarn package manager

## Installation

1. Clone the repository:
```bash
git clone <your-repository-url>
cd peerconnectc2c
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
cp .env.template .env
```

4. Start the application:
```bash
npm start
```

The application will be available at `http://localhost:8080`

## Configuration

The application can be configured through environment variables in the `.env` file:

- `PORT`: Server port (default: 8080)
- `HOST`: Server host URL
- `API_KEY_SECRET`: Secret key for API authentication
- `STUN_SERVER_URL`: STUN server configuration
- `TURN_SERVER_URL`: TURN server configuration

## API Usage

### Create Meeting Room

```bash
curl -X POST "http://localhost:8080/api/v1/meeting" \
  -H "authorization: peerconnectc2c_default_secret" \
  -H "Content-Type: application/json"
```

### Join Meeting Room

```bash
curl -X POST "http://localhost:8080/api/v1/join" \
  -H "authorization: peerconnectc2c_default_secret" \
  -H "Content-Type: application/json" \
  --data '{"room":"test","name":"username"}'
```

## Deployment

### Docker Deployment

1. Copy the Docker Compose template:
```bash
cp docker-compose.template.yml docker-compose.yml
```

2. Build and run:
```bash
docker-compose up -d
```

### Production Deployment

For production environments, ensure proper configuration of:
- HTTPS certificates
- STUN/TURN servers
- Environment variables
- Firewall settings

## Development

### Available Scripts

- `npm start`: Start the production server
- `npm run start-dev`: Start development server with auto-reload
- `npm test`: Run test suite
- `npm run lint`: Format code with Prettier

### Project Structure

```
peerconnectc2c/
├── backend/           # Server-side code
├── frontend/          # Client-side code
├── docs/             # Documentation
├── tests/            # Test files
└── docker-compose.template.yml
```

## Browser Support

- Chrome 60+
- Firefox 55+
- Safari 11+
- Edge 79+

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Technical Requirements

- WebRTC-compatible browser
- Network connectivity for STUN/TURN servers
- Camera and microphone permissions

## Security

- All communications are encrypted using WebRTC's built-in encryption
- No data is stored on servers during calls
- API endpoints require authentication tokens

## Support

For technical issues or questions, please create an issue in the repository.