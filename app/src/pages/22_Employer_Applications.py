import logging
logger = logging.getLogger(__name__)

import streamlit as st
from modules.nav import SideBarLinks
import requests

st.set_page_config(layout = 'wide')

SideBarLinks()

st.title('Applications')

# Phoebe Hwang's userId from your database
API_BASE_URL = "http://web-api:4000"

def fetch_applications_for_position(position_id):
    try:
        resp = requests.get(f"{API_BASE_URL}/applications/{position_id}")
        if resp.status_code == 200:
            return resp.json()
    except Exception as e:
        logger.error(f"Error fetching applications: {e}")
    return []