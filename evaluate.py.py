
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

def evaluate_model(model, X_val, y_val, model_name):
    # Faz a predição
    y_pred = model.predict(X_val)

    # Imprime relatório de métricas
    print(f"--- {model_name} ---")
    print(classification_report(y_val, y_pred))

    # Gera matriz de confusão
    cm = confusion_matrix(y_val, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title(f'Matriz de Confusão - {model_name}')
    plt.xlabel('Predito')
    plt.ylabel('Real')
    plt.savefig(f'confusion_matrix_{model_name}.png')
    plt.close()
