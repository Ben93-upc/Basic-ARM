import pybullet as p
import pybullet_data
import time
import numpy as np
import os # <-- 1. Importa il modulo 'os' per gestire i percorsi

# --- Parametri di Controllo ---
target_angle_j1 = np.pi / 4  # Angolo target per il primo giunto (45 gradi)
target_angle_j2 = np.pi / 2  # Angolo target per il secondo giunto (90 gradi)

# Guadagni del controllore di posizione (simili a Kp e Kd)
pos_gain = 0.05 # Guadagno proporzionale (Kp)
vel_gain = 1.0  # Guadagno derivativo (Kd)

# --- Parametri di Simulazione ---
simulation_steps = 10000 # Numero totale di passi di simulazione
sleep_time_per_step = 1./240. # Tempo di pausa tra un passo e l'altro per la visualizzazione

# --- 1. Inizializzazione della Simulazione ---
physicsClient = p.connect(p.GUI) 
p.setAdditionalSearchPath(pybullet_data.getDataPath()) 

p.setGravity(0, 0, -9.81)
p.configureDebugVisualizer(p.COV_ENABLE_GUI, 0) 
p.resetDebugVisualizerCamera(cameraDistance=3, cameraYaw=30, cameraPitch=-30, cameraTargetPosition=[0,0,1])

planeId = p.loadURDF("plane.urdf")

# --- 2. Caricamento del Modello URDF (MODO ROBUSTO) ---
# <-- 2. Trova il percorso della cartella in cui si trova questo script
script_path = os.path.dirname(os.path.abspath(__file__))
# <-- 3. Combina il percorso dello script con il nome del file URDF
urdf_path = os.path.join(script_path, "two_link_arm.urdf")
print(f"Caricamento URDF dal percorso: {urdf_path}")

startPos = [0, 0, 0]
startOrientation = p.getQuaternionFromEuler([0, 0, 0])
try:
    # <-- 4. Usa il percorso assoluto per caricare il modello
    armId = p.loadURDF(urdf_path, startPos, startOrientation, useFixedBase=True) 
except p.error as e:
    print(f"Errore nel caricamento dell'URDF: {e}")
    print(f"Controlla che 'two_link_arm.urdf' esista nel percorso: {script_path}")
    input("Premi Invio per chiudere...") # Aggiunto per vedere l'errore
    p.disconnect()
    exit()

# --- 3. Interazione con il Modello ---
num_joints = p.getNumJoints(armId)
print(f"Il braccio ha {num_joints} giunti.")
joint_indices = []
for i in range(num_joints):
    info = p.getJointInfo(armId, i)
    joint_name = info[1].decode('utf-8')
    joint_type = info[2]
    if joint_type == p.JOINT_REVOLUTE:
        print(f"  Giunto {i}: '{joint_name}' (rotazionale)")
        joint_indices.append(i)

if len(joint_indices) < 2:
    print("\nErrore: Non sono stati trovati almeno due giunti rotazionali nell'URDF.")
    input("Premi Invio per chiudere la simulazione...")
    p.disconnect()
    exit()

# --- 4. Ciclo di Simulazione ---
print("\nAvvio ciclo di simulazione...")
for i in range(simulation_steps):
    p.setJointMotorControl2(
        bodyUniqueId=armId,
        jointIndex=joint_indices[0], 
        controlMode=p.POSITION_CONTROL,
        targetPosition=target_angle_j1,
        force=100,
        positionGain=pos_gain,
        velocityGain=vel_gain
    )
    p.setJointMotorControl2(
        bodyUniqueId=armId,
        jointIndex=joint_indices[1], 
        controlMode=p.POSITION_CONTROL,
        targetPosition=target_angle_j2,
        force=50,
        positionGain=pos_gain,
        velocityGain=vel_gain
    )
    p.stepSimulation()
    time.sleep(sleep_time_per_step)

print("Simulazione terminata. Il braccio ha raggiunto la posizione target.")
input("Premi Invio per chiudere la simulazione...")
p.disconnect()