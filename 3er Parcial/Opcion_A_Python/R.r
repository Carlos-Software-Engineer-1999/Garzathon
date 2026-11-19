install.packages("nnet")
install.packages("caret")
install.packages("ggplot2")

library(nnet)
library(caret)
library(ggplot2)


set.seed(123)
datos <- data.frame(
  Demanda = runif(100, 50, 200),          
  Oferta = runif(100, 30, 180),          
  Inflacion = runif(100, 2, 8),          
  CostoTransporte = runif(100, 10, 100),  
  Precio = NA                            
)


datos$Precio <- 20 + 0.5 * datos$Demanda - 0.3 * datos$Oferta +
                 2 * datos$Inflacion + 0.4 * datos$CostoTransporte +
                 rnorm(100, 0, 5)


datos_norm <- as.data.frame(scale(datos))


set.seed(123)
indice <- createDataPartition(datos_norm$Precio, p = 0.7, list = FALSE)
entrenamiento <- datos_norm[indice, ]
prueba <- datos_norm[-indice, ]


modelo_rna <- nnet(Precio ~ Demanda + Oferta + Inflacion + CostoTransporte,
                   data = entrenamiento, size = 5, linout = TRUE, maxit = 500)


predicciones <- predict(modelo_rna, newdata = prueba)


mse <- mean((predicciones - prueba$Precio)^2)
cat("Error cuadrático medio (MSE):", round(mse, 4), "\n")


ggplot(data = NULL, aes(x = prueba$Precio, y = predicciones)) +
  geom_point(color = "blue", size = 3) +
  geom_abline(intercept = 0, slope = 1, color = "red") +
  labs(title = "Predicción de precios con Red Neuronal Artificial",
       x = "Precio real (normalizado)",
       y = "Precio predicho (normalizado)") +
  theme_minimal()