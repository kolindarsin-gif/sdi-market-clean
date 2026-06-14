#!/usr/bin/env python
import sqlite3
import os

def add_delivery_confirmation_columns():
    print("=== AJOUT DES COLONNES DE CONFIRMATION DE LIVRAISON ===")

    db_path = 'sdi_market/db.sqlite3'

    if not os.path.exists(db_path):
        print(f"✗ Base de données non trouvée: {db_path}")
        return

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Vérifier si les colonnes existent déjà
        cursor.execute("PRAGMA table_info(marketplace_order)")
        order_columns = [row[1] for row in cursor.fetchall()]

        cursor.execute("PRAGMA table_info(marketplace_deliveryassignment)")
        assignment_columns = [row[1] for row in cursor.fetchall()]

        # Ajouter les colonnes manquantes pour Order
        if 'buyer_confirmed_delivery' not in order_columns:
            cursor.execute("ALTER TABLE marketplace_order ADD COLUMN buyer_confirmed_delivery BOOLEAN DEFAULT 0")
            print("✓ Colonne buyer_confirmed_delivery ajoutée à Order")

        if 'buyer_confirmed_at' not in order_columns:
            cursor.execute("ALTER TABLE marketplace_order ADD COLUMN buyer_confirmed_at DATETIME")
            print("✓ Colonne buyer_confirmed_at ajoutée à Order")

        if 'date_reception_confirmee' not in order_columns:
            cursor.execute("ALTER TABLE marketplace_order ADD COLUMN date_reception_confirmee DATETIME")
            print("✓ Colonne date_reception_confirmee ajoutée à Order")

        # Ajouter les colonnes manquantes pour DeliveryAssignment
        if 'driver_confirmed_delivery' not in assignment_columns:
            cursor.execute("ALTER TABLE marketplace_deliveryassignment ADD COLUMN driver_confirmed_delivery BOOLEAN DEFAULT 0")
            print("✓ Colonne driver_confirmed_delivery ajoutée à DeliveryAssignment")

        if 'driver_confirmed_at' not in assignment_columns:
            cursor.execute("ALTER TABLE marketplace_deliveryassignment ADD COLUMN driver_confirmed_at DATETIME")
            print("✓ Colonne driver_confirmed_at ajoutée à DeliveryAssignment")

        conn.commit()
        conn.close()

        print("✓ Toutes les colonnes de confirmation ont été ajoutées avec succès!")

    except Exception as e:
        print(f"✗ Erreur lors de l'ajout des colonnes: {e}")

if __name__ == '__main__':
    add_delivery_confirmation_columns()