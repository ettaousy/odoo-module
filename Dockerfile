FROM odoo:17

USER root

# Copy your requirements.txt (from custom addons)
COPY ./addons/cutopt/requirements.txt /tmp/requirements.txt

# Install required Python packages
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Switch back to Odoo user (important for permissions)
USER odoo
