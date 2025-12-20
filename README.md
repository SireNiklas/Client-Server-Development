# CS-340 Client-Server Development Portfolio

## Project Overview

This repository contains my work from CS-340, showcasing a full-stack animal shelter dashboard application built for Grazioso Salvare. The project demonstrates connecting a MongoDB database to an interactive web dashboard using Python.

## Project Files

- **animal_shelter.py** - CRUD Python module for MongoDB operations
- **ProjectTwoDashboard.ipynb** (or .py) - Interactive dashboard application using Dash and Plotly
- **README** - Project documentation and reflection

## Reflection

### How do you write programs that are maintainable, readable, and adaptable?

Creating the CRUD Python module in Project One was my first time really building something modular like this. Instead of writing database queries everywhere I needed them, I put all the MongoDB operations (create, read, update, delete) into one file with separate methods. When I got to Project Two and had to connect the dashboard to the database, I just imported my CRUD module and called the methods I'd already written. This saved me a ton of time and made debugging way easier - if something broke with the database connection, I knew exactly where to look. The biggest advantage was not having to copy-paste code all over the place. I could definitely reuse this CRUD module for other projects that need a MongoDB backend, like maybe a personal project or if I needed to build another dashboard for a different dataset.

### How do you approach a problem as a computer scientist?

With the Grazioso Salvare requirements, I had to figure out what they actually needed before jumping into code. I started by looking at their filters - they wanted to search by animal type, breed, location, and training status. So I worked backwards from there to figure out what the database queries needed to do and how to structure the dashboard widgets. This was different from other courses where I usually just implemented algorithms or followed specifications. Here I had to translate what a client wanted into technical requirements. Going forward, I'd approach database projects the same way - understand what the end user needs to do, design the database to support those operations, then build the interface. Breaking it down into steps like that helped a lot.

### What do computer scientists do, and why does it matter?

From this project, I learned that computer scientists build tools that make people's jobs easier. The dashboard I made takes all of Grazioso Salvare's animal shelter data and lets them filter through it quickly instead of manually searching records. They can now find dogs that meet specific rescue training requirements just by clicking a few buttons. This matters because it saves them time and helps them identify rescue candidates faster. For an organization focused on animal rescue, having a tool that speeds up their process means they can potentially help more animals. It's cool seeing how the technical stuff I learned (Python, MongoDB, Dash) actually connects to solving a real problem for an organization.

## Technical Skills Demonstrated

- Python programming
- MongoDB database operations (CRUD)
- Dash and Plotly for data visualization
- RESTful principles for database interaction
- Modular code design and software architecture
- Data filtering and query optimization

## Tools and Technologies

- **Python** - Backend logic and CRUD operations
- **MongoDB** - NoSQL database for animal shelter data
- **Dash** - Web framework for interactive dashboards
- **Plotly** - Data visualization library
- **Pandas** - Data manipulation and analysis
- **Jupyter Notebook** - Development environment
