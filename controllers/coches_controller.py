from models import coches_model


class CochesController:

    def __init__(self,vista):
        self.vista=vista

    def insertar_controller(self):
        v=self.vista
        coche1 = coches_model.CochesModel(v.marca.get(),v.color.get(),v.modelo.get(),v.velocidad.get(),v.potencia.get(),v.asientos.get())
        respuesta = coche1.insertar()
        v.respuesta_sql(respuesta)
        del coche1

    def eliminar_controller(self):
        v=self.vista
        id=v.id.get()
        resp=v.confirmacion_eliminar("eliminar")
        if resp:
            respuesta=coches_model.CochesModel.eliminar(id)
        else:
            respuesta=False
        v.respuesta_sql(respuesta)

    def consultar_controller(self):
        # Solo regresa los datos; la vista es la que los dibuja en la tabla
        return coches_model.CochesModel.consultar()

    def modificar_controller(self):
        v=self.vista
        id=v.id.get()
        coche1 = coches_model.CochesModel(v.marca.get(),v.color.get(),v.modelo.get(),v.velocidad.get(),v.potencia.get(),v.asientos.get())
        respuesta = coche1.actualizar(id)
        v.respuesta_sql(respuesta)
        del coche1

    def buscar_controller(self,tipo_accion):
        id=self.vista.id.get()
        registro=coches_model.CochesModel.buscar(id)
        self.vista.encontrado(registro,tipo_accion)
