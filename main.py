import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import cv2
import numpy as np
import face_recognition as fr
import os
import threading
from datetime import datetime, timedelta
from PIL import Image, ImageTk
import mysql.connector
from mysql.connector import Error
from conection import conectar_bd

class FacialRecognitionApp:
    """
    Beta NeoAsist: Sistema de Control de Asistencia mediante Reconocimiento Facial. Desarrollado para automatizar el registro de usuarios usando Python y visión artificial.

    """
    def __init__(self, root):
        self.root = root
        self.root.title("Beta NeoAsist - Control de Asistencia")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2c3e50')
        
        # --- Variables de Control de Hardware y Datos ---
        self.cap = None
        self.scanning = False
        self.known_face_encodings = []  # Rostros codificados
        self.known_face_names = []      # Nombres/Matrículas correspondientes
        self.last_registrations = {}    # Control de spam de registros
        
        # --- Configuración de Directorios ---
        self.user_pics_path  = "fotos_usuarios" 
        self.captures_path = "capturas"
        os.makedirs(self.user_pics_path, exist_ok=True)
        os.makedirs(self.captures_path, exist_ok=True)
        
        # Inicializar Interfaz y Cargar Datos
        self.setup_ui()
        self.load_user_database()

    def setup_ui(self):
        """Configuración la disposición visual de la aplicación (Tkinter)"""
        pass

    def load_user_database(self):
        """
        Escaneo de la carpeta de usuarios, lectura de las imágenes y generación
        los encodings vectoriales para la comparación facial.
        """
        self.write_log("Sincronizando base de datos local...")
        self.known_face_encodings = []
        self.known_face_names = []
        
        try:
            image_files = [f for f in os.listdir(self.user_pics_path) 
                          if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            for file in image_files:
                path = os.path.join(self.user_pics_path, file)
                image = cv2.imread(path)
                
                if image is not None:
                    # Convertir a RGB (Requerido por face_recognition)
                    rgb_img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                    encoding = fr.face_encodings(rgb_img)
                    
                    if encoding:
                        self.known_face_encodings.append(encoding[0])
                        name = os.path.splitext(file)[0]
                        self.known_face_names.append(name)
                        self.write_log(f"Perfil verificado: {name}")
            
            self.write_log(f"Sincronización completa: {len(self.known_face_names)} usuarios.")
        except Exception as e:
            self.write_log(f"Error en carga de base de datos: {e}")

    def process_biometric_frame(self, frame):
        """
        Lógica de Visión Artificial:
        1. Reduce el frame para velocidad.
        2. Detecta ubicaciones de rostros.
        3. Compara con la base de datos conocida.
        """
        # Reducción a 1/4 para optimizar FPS
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        face_locations = fr.face_locations(rgb_small_frame)
        face_encodings = fr.face_encodings(rgb_small_frame, face_locations)
        
        for encoding, location in zip(face_encodings, face_locations):
            # Margen de error de 0.5 (Tolerancia estricta)
            matches = fr.compare_faces(self.known_face_encodings, encoding, tolerance=0.5)
            distances = fr.face_distance(self.known_face_encodings, encoding)
            
            name = "Desconocido"
            color = (0, 0, 255) # Rojo
            
            if len(distances) > 0:
                best_match_index = np.argmin(distances)
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]
                    color = (0, 255, 0) # Verde
                    self.handle_attendance_logic(name, frame)

            # Dibujar resultados en el frame original (escalando x4)
            y1, x2, y2, x1 = [v * 4 for v in location]
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, name, (x1, y1 - 10), cv2.FONT_HERSHEY_DUPLEX, 0.8, color, 1)
            
        return frame

    def handle_attendance_logic(self, user_id, frame):
        """Gestión del registro evitando duplicados en periodos cortos"""
        now = datetime.now()
        
        # Bloqueo de 10 segundos para el mismo usuario
        if user_id in self.last_registrations:
            if now - self.last_registrations[user_id] < timedelta(seconds=10):
                return
        
        self.last_registrations[user_id] = now
        # Ejecutar inserción en BD en un hilo separado para no congelar la cámara
        threading.Thread(target=self.db_insert_attendance, args=(user_id, frame), daemon=True).start()

    def db_insert_attendance(self, user_id, frame):
        """Insert del registro de asistencia en MySQL con evidencia fotográfica"""
        pass

    def write_log(self, message):
        """Registro de eventos en la consola de la interfaz"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n") # type: ignore
        self.log_text.see(tk.END) # type: ignore