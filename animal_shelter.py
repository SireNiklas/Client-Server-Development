from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        """
        Initialize MongoDB connection with authentication.
        
        Parameters:
        username (str): MongoDB username
        password (str): MongoDB password
        """
        # Connection Variables
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        
        # Initialize Connection
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER, PASS, HOST, PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    def create(self, data):
        """
        Insert a new document into the animals collection.
        
        Parameters:
        data (dict): Dictionary containing the document to insert
        
        Returns:
        bool: True if insert successful, False otherwise
        """
        if data is not None:
            try:
                # Insert the document into the collection
                self.collection.insert_one(data)
                return True
            except Exception as e:
                # If an error occurs, print it and return False
                print(f"An error occurred during create: {e}")
                return False
        else:
            # If data is None, raise an exception
            raise Exception("Nothing to save, because data parameter is empty")

    def read(self, query):
        """
        Query for documents in the animals collection.
        
        Parameters:
        query (dict): Dictionary containing the search criteria
        
        Returns:
        list: List of documents matching the query, empty list if none found
        """
        if query is not None:
            try:
                # Use find() to query the collection
                # Convert cursor to list for easier handling
                cursor = self.collection.find(query)
                results = list(cursor)
                return results
            except Exception as e:
                # If an error occurs, print it and return empty list
                print(f"An error occurred during read: {e}")
                return []
        else:
            # If query is None, raise an exception
            raise Exception("Query parameter is empty")

    def update(self, query, update_data):
        """
        Update document(s) in the animals collection.
        
        Parameters:
        query (dict): Dictionary containing the search criteria
        update_data (dict): Dictionary containing the fields to update
        
        Returns:
        int: Number of documents modified
        """
        if query is not None and update_data is not None:
            try:
                # Use update_many to update all matching documents
                # The $set operator replaces the value of a field
                result = self.collection.update_many(query, {"$set": update_data})
                # Return the count of modified documents
                return result.modified_count
            except Exception as e:
                # If an error occurs, print it and return 0
                print(f"An error occurred during update: {e}")
                return 0
        else:
            # If parameters are None, raise an exception
            raise Exception("Query or update_data parameter is empty")

def delete(self, query):
    """
    Delete document(s) from the animals collection.
    
    Parameters:
    query (dict): Dictionary containing the search criteria
    
    Returns:
    int: Number of documents deleted
    """
    if query is not None:
        try:
            # Use delete_many to delete all matching documents
            result = self.collection.delete_many(query)
            # Return the count of deleted documents
            return result.deleted_count
        except Exception as e:
            # If an error occurs, print it and return 0
            print(f"An error occurred during delete: {e}")
            return 0
    else:
        # If query is None, raise an exception
        raise Exception("Query parameter is empty")