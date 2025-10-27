$(document).ready(function(){
    console.log("chatBot")

    $("#chat_btn").click(function(e){
        e.preventDefault()
        console.log("clicked !!")
        console.log( $("#qustion").val().trim())
        $.ajax({
            url : ``,
            method :"POST",
            data :{
                quest : $("#qustion").val(),
                csrfmiddlewaretoken :$("input[name=csrfmiddlewaretoken]").val()
            },
            success : function(response){
                $("#reply").text(response.answere); 
            }
        })
    })
})