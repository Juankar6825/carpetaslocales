import json
V={
"v1_lo_que_toleras":("neox_habla.png",[
 {"tipo":"palabra","inicio":0.1,"fin":3.0,"texto":"No manifiestas lo que *quieres*","tam":96,"y":300},
 {"tipo":"destello","inicio":0.5,"fin":3.0,"x":860,"y":200},
 {"tipo":"palabra","inicio":3.0,"fin":10.6,"texto":"Manifiestas lo que *toleras*","tam":80,"y":300},
 {"tipo":"pasos","inicio":4.6,"fin":10.6,"marcas":[6.4,7.9,9.4],"ritmo":0.3,"y":560,"items":[{"icono":"reloj","texto":"El café frío que|te bebes igual"},{"icono":"mensaje","texto":"El sí de las|siete de la tarde"},{"icono":"llave","texto":"La suscripción que|pagas y no usas"}]},
 {"tipo":"rotulo","inicio":10.4,"fin":13.2,"icono":"reloj","titulo":"Se repite cada *semana*","sub":"lo que toleras"},
 {"tipo":"llamada","inicio":13.0,"arriba":"¿Qué toleras tú?","texto":"Escribe *HOY*"}]),
"v2_manana_empiezo":("neox_vertical.png",[
 {"tipo":"palabra","inicio":0.1,"fin":3.0,"texto":"Lo dije en enero. Lo dije en septiembre. Lo dije *anoche*","tam":82,"y":260},
 {"tipo":"palabra","inicio":3.0,"fin":5.2,"texto":"«Mañana empiezo»","tam":110,"y":700,"tachar":4.1},
 {"tipo":"palabra","inicio":5.0,"fin":10.6,"texto":"Empieza en los próximos *5 minutos*","tam":70,"y":300},
 {"tipo":"pasos","inicio":5.4,"fin":10.6,"marcas":[7.0,8.4,9.8],"ritmo":0.3,"y":560,"items":[{"icono":"mensaje","texto":"Una|llamada"},{"icono":"libro","texto":"Una|página"},{"icono":"sol","texto":"Un|paseo"}]},
 {"tipo":"rotulo","inicio":10.4,"fin":13.2,"icono":"rayo","titulo":"Manifestar es *demostrar*"},
 {"tipo":"llamada","inicio":13.0,"arriba":"¿Empiezas hoy?","texto":"Escribe *YA*"}]),
"v3_el_dia_25":("esc_facturas.png",[
 {"tipo":"palabra","inicio":0.1,"fin":3.0,"texto":"Abría la app del banco con un ojo *cerrado*","tam":88,"y":280},
 {"tipo":"palabra","inicio":3.0,"fin":10.6,"texto":"No era mala suerte. Era lo que no *miraba*","tam":66,"y":280},
 {"tipo":"pasos","inicio":4.8,"fin":10.6,"marcas":[6.5,8.0,9.5],"ritmo":0.3,"y":560,"items":[{"icono":"llave","texto":"La suscripción|que no usaba"},{"icono":"lupa","texto":"La comisión que|no reclamaba"},{"icono":"mensaje","texto":"La charla de sueldo|que aplazaba"}]},
 {"tipo":"rotulo","inicio":10.4,"fin":13.2,"icono":"lupa","titulo":"Lo que no miras no *cambia*"},
 {"tipo":"llamada","inicio":13.0,"arriba":"¿Te atreves a mirar?","texto":"Escribe *MIRO*"}]),
}
for k,(img,pz) in V.items():
    D={"dur":15.0,"fondo":"transparente","calidez":0.35,"piezas":[{"tipo":"palabra","inicio":0,"fin":14.0,"texto":"NEOX · DEL LIBRO EL GRAN MANIFESTADOR","tam":30,"y":110}]+pz}
    open(f"{k}.js","w").write("window.ANIM="+json.dumps(D,ensure_ascii=False)+";")
    open(f"{k}.img","w").write(img)
print("ok")
