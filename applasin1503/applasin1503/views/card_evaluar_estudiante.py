import reflex as rx
from ..backend.login_state import LoginState
from datetime import datetime

from ..model.historial_model import Historial
from ..backend.tabla_estudiantes_inscritos_a_un_curso_state import TableEstudianteInscritoState

from ..backend.connect_db import connect
from sqlmodel import Session, select,col, asc, or_,desc,and_


class FormNotaState(rx.State):
    nota1:str
    nota2:str
    nota3:str

    lista_notas:list[int]=[0,0,0]
    nota_f:int=0

    id_estudiante:int
    id_historial:int
    id_curso:int
    id_instructor:int
    

    @rx.event
    def change_nota1(self, value: str):
        """Change the select value var."""
        self.nota1 = value
        if self.nota1.isdigit():
            self.lista_notas[0]=int(self.nota1)
        else: 
            self.lista_notas[0]=0
            #self.nota_f=(self.nota_f)+int(self.nota1)
        self.nota_f=sum(self.lista_notas)
        
    @rx.event
    def change_nota2(self, value: str):
        """Change the select value var."""
        self.nota2 = value
        if self.nota2.isdigit():
            self.lista_notas[1]=int(self.nota2)
        else: 
            self.lista_notas[1]=0
        self.nota_f=sum(self.lista_notas)
        
    @rx.event
    def change_nota3(self, value: str):
        """Change the select value var."""
        self.nota3 = value
        if self.nota3.isdigit():
            self.lista_notas[2]=int(self.nota3)
        else: 
            self.lista_notas[2]=0
        self.nota_f=sum(self.lista_notas)
        
    def reset_atributos(self):
        self.lista_notas[0]=0
        self.lista_notas[1]=0
        self.lista_notas[2]=0
        self.setvar("nota1", "")
        self.setvar("nota2", "")
        self.setvar("nota3", "")

        self.setvar("nota_f", 0)
    


    @rx.event
    def submit(self, form_data):
        return rx.toast(form_data)
    
    @rx.var
    def invalid_Nota1(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        if (self.nota1.isdigit()):
            if int(self.nota1)>-1 and int(self.nota1)<101:
                #self.nota_f=self.nota_f+int(self.nota1)
                return False
        return True


    @rx.var
    def invalid_Nota2(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        if (self.nota2.isdigit()):
            if int(self.nota2)>-1 and int(self.nota2)<101:
                #self.nota_f=self.nota_f+int(self.nota2)
                return False
        return True
    @rx.var
    def invalid_Nota3(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        if (self.nota3.isdigit()):
            if int(self.nota3)>-1 and int(self.nota3)<101:
                #self.nota_f=self.nota_f+int(self.nota3)
                return False
        return True
    
    #@rx.var
    def invalid_Nota_f(self)->bool:  ###
        #return not (self.cedula_identidad.isalnum())
        #if (self.nota_f.isdigit()):
        if (self.nota_f)>-1 and (self.nota_f)<101:
                return False
        return True
    # def sumar_notas(self):
    #     self.nota_f=0
    #     if self.nota1.isdigit():
    #         self.nota_f=int(self.nota_f)+int(self.nota1)
    #     else:
    #         self.
    #     if self.nota2.isdigit():
    #         self.nota_f=int(self.nota_f)+int(self.nota2)
    #     if self.nota3.isdigit():
    #         self.nota_f=int(self.nota_f)+int(self.nota3)
    
    @rx.var
    def validate_fields(self)->bool:
        # if self.nota1.isdigit():
        #     self.nota_f=int(self.nota_f)+int(self.nota1)
        # if self.nota2.isdigit():
        #     self.nota_f=int(self.nota_f)+int(self.nota2)
        # if self.nota3.isdigit():
        #     self.nota_f=int(self.nota_f)+int(self.nota3)

        return(
            self.invalid_Nota1
            # or self.invalid_Nota2
            # or self.invalid_Nota3
            or self.invalid_Nota_f()
        )
    
    # #@rx.background
    # def guardar_evaluacion(self,id_estudiante,id_curso):
        
        
        
        
    #     self.reset_atributos()
    def preparar_para_evaluar_estudiante(self,id_historial:int,id_curso:int):
        self.id_historial=id_historial
        self.id_curso=id_curso

    @rx.event(background=True)
    async def actualizar_evaluacion_historial(self,id_login:int):

        async with self:
            try:
                
                fecha_actual = datetime.now()
                print("\n\n -------------------------------------------     actualizar_evaluacion_historial      -------------------------------------------- ")
                print("fecha accct:::::     ",fecha_actual)
                print(" fecha cad      :.   ",str(fecha_actual))
                print("id historial: ",self.id_historial)
                print("nota asignada : ",self.nota_f)
                print(" -------------------------------------------- \n\n\n\n   ")

                hist=Historial(id=self.id_historial,fecha_evaluacion=str(fecha_actual),nota=self.nota_f)
                self.actualizar_historial(historial_nueva=hist)
                
                self.reset_atributos()

                #return rx.redirect("/")
                #TableEstudianteInscritoState.load_entries_detalleEstudianteInscrito(TableEstudianteInscritoState.id_curso)
                TableEstudianteInscritoState.load_entries_detalleEstudianteInscrito(self.id_curso)
                return rx.redirect("/index_d")
                
            except BaseException as be:
                    #self.error_save_user=True
                    print(" errrrr  actualizar_evaluacion_historial    ",be.args)
                    #self.error=be.args

    def actualizar_historial(self,historial_nueva:Historial):
        engine=connect()
        with Session(engine) as session:

            statement = select(Historial).where(Historial.id==historial_nueva.id)  
            results = session.exec(statement)  
            histor = results.one()  
            print("historial 1:", histor)  

            histor.nota=historial_nueva.nota
            histor.fecha_evaluacion=historial_nueva.fecha_evaluacion
            
            session.add(histor)
            session.commit()  


def form_evaluacion(nombre_completo_e:str) -> rx.Component:
    return rx.card(
        rx.form(
            rx.hstack(
                #rx.image(src="/envelope.png"),
                rx.vstack(
                    rx.heading(f"{nombre_completo_e}"),
                    # rx.text(
                    #     "cccccccccc",
                    # ),
                ),
            ),
            rx.divider(),
                                                                
            rx.hstack(
                field_form_component_general_numeric_nota("Nota","...","Ingrese un número entre 0 y 100","nota1",
                                                        FormNotaState.change_nota1,FormNotaState.invalid_Nota1),
                # field_form_component_general_numeric_nota("Nota 2","...","Ingrese un número entre 0 y 100","nota2",
                #                                         FormNotaState.change_nota2,FormNotaState.invalid_Nota2),
                # field_form_component_general_numeric_nota("Nota 3","...","Ingrese un número entre 0 y 100","nota3",
                #                                         FormNotaState.change_nota3,FormNotaState.invalid_Nota3),
            ),

            rx.flex(
                rx.text("Nota de Asignación ", size="4", weight="medium"),
                        rx.heading(
                            f"{FormNotaState.nota_f}/100",
                            size="6",
                            weight="bold",
                        ),
                        
                        spacing="1",
                        height="100%",
                        align_items="start",
                        width="100%",

                        direction="column",
                    ),
            rx.dialog.close(
                    rx.form.submit(
                        rx.cond(
                                    True,
                                    #rx.chakra.spinner(color="red",size="xs"),
                                    rx.button(
                                        "Actualizar Nota",
                                        disabled=FormNotaState.validate_fields,
                                        #on_click=TableEstudianteInscritoState.load_entries_detalleEstudianteInscrito(TableEstudianteInscritoState.id_curso)
                                        #width="30vw"
                                        #on_click=rx.toast.success("se ha creado con exito el usuario!"),
                                    ),
                                    
                                ),
                        as_child=True, 
                    ),
            ),

            on_submit=FormNotaState.actualizar_evaluacion_historial(LoginState.id_login),
            reset_on_submit=True,
        ),
        as_child=True,
    )


def field_form_component_general_numeric_nota(label:str,placeholder:str,message_validate:str,name:str,
                                 on_change_function,show)->rx.Component:
    return rx.form.field(
        rx.flex(
            rx.flex(
                rx.hstack(
                    rx.form.label(label,rx.text.span("*", color="red"),),
                    
                ),
                
                rx.hstack(
                    rx.form.message(
                        #message_validate,
                        rx.icon("octagon_x", color="red"),
                        name=name,
                        match="valueMissing",
                        force_match=show,
                        color="red"
                    ),
                    rx.form.message(
                        #message_validate,
                        rx.icon("circle_check_big", color="green"),
                        name=name,
                        match="valueMissing",
                        force_match=~show,
                        color="red"
                    ),
                ),
                justify="between",
            ),
            
            rx.form.control(
                rx.input(
                    placeholder=placeholder,
                    on_change=on_change_function,
                    name=name,
                    type="tel",
                    required=True
                ),
                as_child=True
            ),
            
                        

            direction="column",
            spacing="2",
            align="stretch"
        ),
        name=name,
        #width="30vw", #########3
        width="100%",
    )