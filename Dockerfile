# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY backend/ .

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser
RUN chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Run the application
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "main:app", "--workers", "4"]

Stage 1: Build (TypeScript compile karne ke liye)


# FROM node:20-alpine AS builder
# WORKDIR /app
# COPY package*.json ./
# RUN npm install
# COPY . .
# RUN npm run build   # Ye tsc compile karega (dist folder banega)

# # Stage 2: Final small image (sirf JS files + node_modules)
# FROM node:20-alpine
# WORKDIR /app
# COPY --from=builder /app/package*.json ./
# COPY --from=builder /app/dist ./dist
# RUN npm install --production   # sirf production dependencies
# EXPOSE 3000                    # apna port change kar sakti ho
# CMD ["node", "dist/index.js"]  # ya jo tumhara start file hai (jaise dist/server.js)