#!/bin/bash

docker compose up -d
sleep 5
docker exec -it odoo_main pip install -r /mnt/extra-addons/cutopt/requirements.txt
docker exec -it odoo_main odoo -u cutopt -d odoo --db_host=db -p 5432 -r odoo -w odoo
