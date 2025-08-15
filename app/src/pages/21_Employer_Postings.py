import logging
logger = logging.getLogger(__name__)

import streamlit as st
from modules.nav import SideBarLinks
import requests

st.set_page_config(layout = 'wide')

SideBarLinks()

st.title('Co-op Postings')

# Phoebe Hwang's userId from your database
API_BASE_URL = "http://web-api:4000"

def post_new_position(position_data):
    try:
        resp = requests.post(f"{API_BASE_URL}/createsPos/coopPosition", json=position_data)
        return resp.status_code in (200, 201)
    except Exception as e:
        logger.error(f"Error posting new position: {e}")
        return False