from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file
import json
import datetime
import random
import os
from functools import wraps
import io
import base64
from datetime import timedelta

app = Flask(__name__)
app.secret_key = 'theatrehub_secret_key_2024'
app.permanent_session_lifetime = timedelta(days=30)

# ==================== SAMPLE DATA ====================

def generate_comprehensive_data():
    """Generate comprehensive theatre and shows data"""
    
    # Cities and locations
    cities_data = {
        "Mumbai": ["Andheri", "Bandra", "Juhu", "Colaba", "Sion", "Chembur", "Dadar", "Powai", "Thane", "Goregaon"],
        "Delhi": ["Connaught Place", "Saket", "Dwarka", "Rajouri", "Vasant Kunj", "Lajpat Nagar"],
        "Bangalore": ["Koramangala", "Indiranagar", "MG Road", "Whitefield", "Jayanagar"],
        "Chennai": ["T Nagar", "Anna Nagar", "Adyar", "Velachery", "Porur"],
        "Hyderabad": ["Banjara Hills", "Jubilee Hills", "Hitech City", "Secunderabad"],
        "Kolkata": ["Park Street", "Salt Lake", "Howrah", "New Town"]
    }

    # Comprehensive genres and languages
    genres = [
        "Drama", "Comedy", "Tragedy", "Musical", "Experimental", "Thriller", 
        "Romance", "Historical", "Biographical", "Mythological", "Fantasy",
        "Satire", "Political", "Family", "Social", "Crime", "Mystery",
        "Folklore", "Traditional", "Contemporary", "Absurd", "Horror"
    ]

    languages = [
        "Hindi", "English", "Tamil", "Telugu", "Marathi", "Kannada", 
        "Malayalam", "Gujarati", "Bengali", "Punjabi", "Urdu", "Sanskrit"
    ]

    # Generate 100+ shows
    shows = []
    
    # Tamil Shows (25)
    tamil_shows = [
        {"id": 101, "title": "Nandanar Charithram", "genre": "Drama", "language": "Tamil", "duration": "2h 45m", "rating": 4.7, "image": "/static/images/tamil1.jpg", "description": "The inspiring story of Saint Nandanar", "cast": ["Rajiv Menon", "Priya Narayanan", "Karthik Kumar"], "director": "M. S. Vishwanathan", "content_rating": "U", "tags": ["Spiritual", "Historical", "Classic"]},
        {"id": 102, "title": "Karnan", "genre": "Historical", "language": "Tamil", "duration": "2h 30m", "rating": 4.5, "image": "/static/images/tamil2.jpg", "description": "The tragic tale of Karna from Mahabharata", "cast": ["Surya Prakash", "Lakshmi Priya", "Arun Kumar"], "director": "R. S. Prakash", "content_rating": "U", "tags": ["Mythological", "Epic", "Tragic"]},
        {"id": 103, "title": "Manonmaniam", "genre": "Drama", "language": "Tamil", "duration": "2h 15m", "rating": 4.3, "image": "/static/images/tamil3.jpg", "description": "Classic Tamil literary drama", "cast": ["Vikram Sundar", "Anjali Rao", "Mohan Raj"], "director": "K. Balachander", "content_rating": "U", "tags": ["Literary", "Classic", "Drama"]},
        {"id": 104, "title": "Arichandra", "genre": "Mythological", "language": "Tamil", "duration": "3h 00m", "rating": 4.6, "image": "/static/images/tamil4.jpg", "description": "The story of King Harishchandra", "cast": ["Ramesh Kumar", "Sita Raman", "Dev Anand"], "director": "S. Ramanathan", "content_rating": "U", "tags": ["Mythological", "Truth", "Royal"]},
        {"id": 105, "title": "Kovalan Kannagi", "genre": "Tragedy", "language": "Tamil", "duration": "2h 50m", "rating": 4.8, "image": "/static/images/tamil5.jpg", "description": "Based on Silapathikaram", "cast": ["Arjun Nair", "Meera Krishnan", "Prakash Joshi"], "director": "M. K. Siva", "content_rating": "U", "tags": ["Epic", "Love", "Tragedy"]},
        {"id": 106, "title": "Raja Raja Cholan", "genre": "Historical", "language": "Tamil", "duration": "2h 40m", "rating": 4.4, "image": "/static/images/tamil6.jpg", "description": "Life of great Chola emperor", "cast": ["Sathish Kumar", "Priya Das", "Ravi Varma"], "director": "K. S. Ravi", "content_rating": "U", "tags": ["Historical", "Empire", "Royal"]},
        {"id": 107, "title": "Namma Ooru Natchathiram", "genre": "Comedy", "language": "Tamil", "duration": "2h 10m", "rating": 4.2, "image": "/static/images/tamil7.jpg", "description": "Modern urban comedy drama", "cast": ["Vivek Anand", "Sneha Reddy", "Karthik S"], "director": "R. Madhavan", "content_rating": "UA", "tags": ["Comedy", "Urban", "Contemporary"]},
        {"id": 108, "title": "Madurai Veeran", "genre": "Folklore", "language": "Tamil", "duration": "2h 35m", "rating": 4.3, "image": "/static/images/tamil8.jpg", "description": "Folk tale of Madurai Veeran", "cast": ["Surya Prakash", "Lakshmi Nair", "Raj Kumar"], "director": "M. S. Gopal", "content_rating": "U", "tags": ["Folklore", "Heroic", "Traditional"]},
        {"id": 109, "title": "Ponniyin Selvan", "genre": "Historical", "language": "Tamil", "duration": "3h 10m", "rating": 4.7, "image": "/static/images/tamil9.jpg", "description": "Adaptation of Kalki's novel", "cast": ["Vikram Aditya", "Aishwarya N", "Kamal R"], "director": "Mani Ratnam", "content_rating": "U", "tags": ["Historical", "Epic", "Political"]},
        {"id": 110, "title": "Sivagamiyin Sabatham", "genre": "Historical", "language": "Tamil", "duration": "2h 55m", "rating": 4.5, "image": "/static/images/tamil10.jpg", "description": "Pallava period drama", "cast": ["Arun Kumar", "Sivagami R", "Prakash Raj"], "director": "K. S. Sethu", "content_rating": "U", "tags": ["Historical", "War", "Drama"]},
        {"id": 111, "title": "Vikramadhithyan", "genre": "Fantasy", "language": "Tamil", "duration": "2h 20m", "rating": 4.1, "image": "/static/images/tamil11.jpg", "description": "Fantasy adventure drama", "cast": ["Vikram S", "Adithya R", "Priya M"], "director": "S. Shankar", "content_rating": "UA", "tags": ["Fantasy", "Adventure", "Mythical"]},
        {"id": 112, "title": "Nadagam", "genre": "Musical", "language": "Tamil", "duration": "2h 45m", "rating": 4.4, "image": "/static/images/tamil12.jpg", "description": "Traditional Tamil musical", "cast": ["S. P. Balasubrahmanyam", "K. S. Chithra", "Manoj Kumar"], "director": "Ilaiyaraaja", "content_rating": "U", "tags": ["Musical", "Traditional", "Cultural"]},
        {"id": 113, "title": "Chennai 600028", "genre": "Comedy", "language": "Tamil", "duration": "2h 15m", "rating": 4.6, "image": "/static/images/tamil13.jpg", "description": "Urban cricket comedy", "cast": ["Jai S", "Premgi A", "Vaibhav R"], "director": "Venkat Prabhu", "content_rating": "UA", "tags": ["Comedy", "Sports", "Friendship"]},
        {"id": 114, "title": "Muthu", "genre": "Drama", "language": "Tamil", "duration": "2h 30m", "rating": 4.3, "image": "/static/images/tamil14.jpg", "description": "Classic family drama", "cast": ["Rajinikanth", "Meena K", "Sarath Kumar"], "director": "K. S. Ravikumar", "content_rating": "U", "tags": ["Family", "Drama", "Classic"]},
        {"id": 115, "title": "Pariyerum Perumal", "genre": "Social", "language": "Tamil", "duration": "2h 25m", "rating": 4.7, "image": "/static/images/tamil15.jpg", "description": "Social justice drama", "cast": ["Kathir S", "Anandhi M", "G. Marimuthu"], "director": "Mari Selvaraj", "content_rating": "UA", "tags": ["Social", "Drama", "Justice"]},
        {"id": 116, "title": "Vada Chennai", "genre": "Crime", "language": "Tamil", "duration": "2h 50m", "rating": 4.5, "image": "/static/images/tamil16.jpg", "description": "North Chennai gang drama", "cast": ["Dhanush K", "Aishwarya R", "Samuthirakani"], "director": "Vetrimaaran", "content_rating": "A", "tags": ["Crime", "Gang", "Political"]},
        {"id": 117, "title": "Super Deluxe", "genre": "Experimental", "language": "Tamil", "duration": "2h 40m", "rating": 4.4, "image": "/static/images/tamil17.jpg", "description": "Interconnected stories drama", "cast": ["Vijay Sethupathi", "Fahadh Faasil", "Samantha R"], "director": "Thiagarajan K", "content_rating": "A", "tags": ["Experimental", "Anthology", "Drama"]},
        {"id": 118, "title": "Kaala", "genre": "Political", "language": "Tamil", "duration": "2h 35m", "rating": 4.2, "image": "/static/images/tamil18.jpg", "description": "Political drama about land rights", "cast": ["Rajinikanth", "Nana Patekar", "Huma Qureshi"], "director": "Pa. Ranjith", "content_rating": "UA", "tags": ["Political", "Social", "Drama"]},
        {"id": 119, "title": "Petta", "genre": "Action", "language": "Tamil", "duration": "2h 45m", "rating": 4.6, "image": "/static/images/tamil19.jpg", "description": "Action packed entertainer", "cast": ["Rajinikanth", "Nawazuddin S", "Simran B"], "director": "Karthik Subbaraj", "content_rating": "UA", "tags": ["Action", "Thriller", "Entertainer"]},
        {"id": 120, "title": "Asuran", "genre": "Period", "language": "Tamil", "duration": "2h 20m", "rating": 4.8, "image": "/static/images/tamil20.jpg", "description": "Period revenge drama", "cast": ["Dhanush K", "Manju Warrier", "Ken Karunas"], "director": "Vetrimaaran", "content_rating": "UA", "tags": ["Period", "Revenge", "Social"]},
        {"id": 121, "title": "Jai Bhim", "genre": "Legal", "language": "Tamil", "duration": "2h 45m", "rating": 4.9, "image": "/static/images/tamil21.jpg", "description": "Legal drama based on true events", "cast": ["Surya S", "Lijomol Jose", "Manikandan K"], "director": "T. J. Gnanavel", "content_rating": "UA", "tags": ["Legal", "Drama", "True Story"]},
        {"id": 122, "title": "Karnan", "genre": "Social", "language": "Tamil", "duration": "2h 35m", "rating": 4.7, "image": "/static/images/tamil22.jpg", "description": "Social empowerment drama", "cast": ["Dhanush K", "Rajisha V", "Lal Jose"], "director": "Mari Selvaraj", "content_rating": "UA", "tags": ["Social", "Empowerment", "Drama"]},
        {"id": 123, "title": "Sarpatta Parambarai", "genre": "Sports", "language": "Tamil", "duration": "2h 50m", "rating": 4.8, "image": "/static/images/tamil23.jpg", "description": "Boxing sports drama", "cast": ["Arya B", "John K", "Dushara V"], "director": "Pa. Ranjith", "content_rating": "UA", "tags": ["Sports", "Boxing", "Drama"]},
        {"id": 124, "title": "Vikram Vedha", "genre": "Crime", "language": "Tamil", "duration": "2h 25m", "rating": 4.6, "image": "/static/images/tamil24.jpg", "description": "Crime thriller based on folklore", "cast": ["Madhavan R", "Vijay Sethupathi", "Shraddha S"], "director": "Pushkar-Gayathri", "content_rating": "UA", "tags": ["Crime", "Thriller", "Folklore"]},
        {"id": 125, "title": "96", "genre": "Romance", "language": "Tamil", "duration": "2h 40m", "rating": 4.7, "image": "/static/images/tamil25.jpg", "description": "Romantic reunion drama", "cast": ["Vijay Sethupathi", "Trisha K", "Devadarshini"], "director": "C. Prem Kumar", "content_rating": "U", "tags": ["Romance", "Drama", "Reunion"]}
    ]

    # Telugu Shows (20)
    telugu_shows = [
        {"id": 201, "title": "Bhakta Prahlada", "genre": "Mythological", "language": "Telugu", "duration": "2h 30m", "rating": 4.6, "image": "/static/images/telugu1.jpg", "description": "Story of devotee Prahlada", "cast": ["N. T. Rama Rao", "S. V. Ranga Rao", "Jamuna"], "director": "K. V. Reddy", "content_rating": "U", "tags": ["Mythological", "Devotional", "Classic"]},
        {"id": 202, "title": "Maya Bazaar", "genre": "Fantasy", "language": "Telugu", "duration": "2h 50m", "rating": 4.8, "image": "/static/images/telugu2.jpg", "description": "Mythological fantasy classic", "cast": ["N. T. Rama Rao", "Akkineni Nageswara Rao", "Savitri"], "director": "K. V. Reddy", "content_rating": "U", "tags": ["Fantasy", "Mythological", "Comedy"]},
        {"id": 203, "title": "Nartanasala", "genre": "Historical", "language": "Telugu", "duration": "2h 25m", "rating": 4.4, "image": "/static/images/telugu3.jpg", "description": "Dance drama from Mahabharata", "cast": ["S. V. Ranga Rao", "Kanta Rao", "Saroja Devi"], "director": "Kadri Venkata Reddy", "content_rating": "U", "tags": ["Historical", "Dance", "Mythological"]},
        {"id": 204, "title": "Keechaka Vadha", "genre": "Mythological", "language": "Telugu", "duration": "2h 35m", "rating": 4.3, "image": "/static/images/telugu4.jpg", "description": "Story of Keechaka's death", "cast": ["Chittor V. Nagaiah", "Kannamba", "L. V. Prasad"], "director": "Y. V. Rao", "content_rating": "U", "tags": ["Mythological", "Epic", "Drama"]},
        {"id": 205, "title": "Bhookailas", "genre": "Mythological", "language": "Telugu", "duration": "2h 40m", "rating": 4.5, "image": "/static/images/telugu5.jpg", "description": "Ravana's story adaptation", "cast": ["N. T. Rama Rao", "S. V. Ranga Rao", "Rushyendramani"], "director": "K. V. Reddy", "content_rating": "U", "tags": ["Mythological", "Epic", "Drama"]},
        {"id": 206, "title": "Donga Ramudu", "genre": "Comedy", "language": "Telugu", "duration": "2h 15m", "rating": 4.2, "image": "/static/images/telugu6.jpg", "description": "Classic Telugu comedy", "cast": ["N. T. Rama Rao", "Jamuna", "Ramakrishna"], "director": "K. Kameswara Rao", "content_rating": "U", "tags": ["Comedy", "Classic", "Entertainer"]},
        {"id": 207, "title": "Gundamma Katha", "genre": "Drama", "language": "Telugu", "duration": "2h 30m", "rating": 4.4, "image": "/static/images/telugu7.jpg", "description": "Family relationship drama", "cast": ["N. T. Rama Rao", "Akkineni Nageswara Rao", "Savitri"], "director": "K. Kameswara Rao", "content_rating": "U", "tags": ["Family", "Drama", "Classic"]},
        {"id": 208, "title": "Missamma", "genre": "Comedy", "language": "Telugu", "duration": "2h 25m", "rating": 4.6, "image": "/static/images/telugu8.jpg", "description": "Classic comedy drama", "cast": ["Akkineni Nageswara Rao", "Savitri", "Relangi"], "director": "L. V. Prasad", "content_rating": "U", "tags": ["Comedy", "Romance", "Classic"]},
        {"id": 209, "title": "Pandanti Kapuram", "genre": "Social", "language": "Telugu", "duration": "2h 20m", "rating": 4.3, "image": "/static/images/telugu9.jpg", "description": "Social reform drama", "cast": ["Krishna G", "Vanisri", "Gummadi"], "director": "K. S. R. Das", "content_rating": "U", "tags": ["Social", "Drama", "Reform"]},
        {"id": 210, "title": "Muthyala Muggu", "genre": "Family", "language": "Telugu", "duration": "2h 35m", "rating": 4.5, "image": "/static/images/telugu10.jpg", "description": "Family values drama", "cast": ["Sobhan Babu", "Jayaprada", "Raogopal Rao"], "director": "Bapu", "content_rating": "U", "tags": ["Family", "Drama", "Values"]},
        {"id": 211, "title": "Sankarabharanam", "genre": "Musical", "language": "Telugu", "duration": "2h 45m", "rating": 4.8, "image": "/static/images/telugu11.jpg", "description": "Classical music drama", "cast": ["J. V. Somayajulu", "Manju Bhargavi", "Chandra Mohan"], "director": "K. Viswanath", "content_rating": "U", "tags": ["Musical", "Classical", "Drama"]},
        {"id": 212, "title": "Sagara Sangamam", "genre": "Dance", "language": "Telugu", "duration": "2h 50m", "rating": 4.7, "image": "/static/images/telugu12.jpg", "description": "Dance oriented drama", "cast": ["Kamal Haasan", "Jayaprada", "Sarath Babu"], "director": "K. Viswanath", "content_rating": "U", "tags": ["Dance", "Musical", "Drama"]},
        {"id": 213, "title": "Swathi Muthyam", "genre": "Romance", "language": "Telugu", "duration": "2h 40m", "rating": 4.6, "image": "/static/images/telugu13.jpg", "description": "Romantic drama", "cast": ["Kamal Haasan", "Raadhika", "Sarath Babu"], "director": "K. Viswanath", "content_rating": "U", "tags": ["Romance", "Drama", "Social"]},
        {"id": 214, "title": "Rudraveena", "genre": "Social", "language": "Telugu", "duration": "2h 30m", "rating": 4.4, "image": "/static/images/telugu14.jpg", "description": "Social message drama", "cast": ["Chiranjeevi", "Shobana", "Jagapathi Babu"], "director": "K. Balachander", "content_rating": "U", "tags": ["Social", "Drama", "Music"]},
        {"id": 215, "title": "Geethanjali", "genre": "Romance", "language": "Telugu", "duration": "2h 25m", "rating": 4.5, "image": "/static/images/telugu15.jpg", "description": "Romantic thriller", "cast": ["Nagarjuna", "Girija Shettar", "Raghuvaran"], "director": "Mani Ratnam", "content_rating": "UA", "tags": ["Romance", "Thriller", "Drama"]},
        {"id": 216, "title": "Annamayya", "genre": "Biographical", "language": "Telugu", "duration": "2h 55m", "rating": 4.7, "image": "/static/images/telugu16.jpg", "description": "Saint Annamacharya biography", "cast": ["Nagarjuna", "Bhanupriya", "Ramya Krishnan"], "director": "K. Raghavendra Rao", "content_rating": "U", "tags": ["Biographical", "Devotional", "Historical"]},
        {"id": 217, "title": "Sri Ramadasu", "genre": "Biographical", "language": "Telugu", "duration": "2h 45m", "rating": 4.6, "image": "/static/images/telugu17.jpg", "description": "Saint Ramadasu's life story", "cast": ["Nagarjuna", "Sneha", "Bhoomika Chawla"], "director": "K. Raghavendra Rao", "content_rating": "U", "tags": ["Biographical", "Devotional", "Historical"]},
