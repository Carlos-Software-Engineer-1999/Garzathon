// ==========================================
// VARIABLES GLOBALES
// ==========================================
let trexImg, trexCollidedImg, trex;
let groundImg, ground, invisibleGround;
let cloudImg, cloud;
let obstacle1, obstacle2, obstacle3, obstacle4, obstacle5, obstacle6;
let gameOverImg, restartImg, gameOver, restart;
let obstaclesGroup, cloudsGroup;
let gameState = "play";

// ==========================================
// PRELOAD: Cargamos TODOS los archivos
// ==========================================
function preload() {
  trexImg = loadAnimation("trex1.png", "trex3.png", "trex4.png");
  trexCollidedImg = loadImage("trex_collided.png");
  groundImg = loadImage("ground2.png");
  cloudImg = loadImage("cloud.png");
  obstacle1 = loadImage("obstacle1.png");
  obstacle2 = loadImage("obstacle2.png");
  obstacle3 = loadImage("obstacle3.png");
  obstacle4 = loadImage("obstacle4.png");
  obstacle5 = loadImage("obstacle5.png");
  obstacle6 = loadImage("obstacle6.png");
  gameOverImg = loadImage("gameOver.png");
  restartImg = loadImage("restart.png");
}

// ==========================================
// SETUP: Configuración inicial
// ==========================================
function setup() {
  createCanvas(600, 400);

  // --- Suelo visible ---
  ground = createSprite(300, 190, 600, 10);
  ground.addImage(groundImg);
  ground.velocityX = -3;
  ground.x = width / 2;

  // --- Suelo invisible ---
  invisibleGround = createSprite(300, 205, 600, 10);
  invisibleGround.visible = false;

  // --- Dinosaurio ---
  trex = createSprite(60, 165, 20, 50);
  trex.addAnimation("corriendo", trexImg);
  trex.addAnimation("choque", trexCollidedImg);
  trex.scale = 0.7;
  
  // ¡AQUÍ ESTÁ LA MAGIA! Ajustamos la caja de colisión del Trex
  // setCollider("rectangle", offsetX, offsetY, ancho, alto)
  trex.setCollider("rectangle", 0, 10, 15, 30); 

  // --- Grupos ---
  obstaclesGroup = new Group();
  cloudsGroup = new Group();

  // --- Pantalla de Game Over ---
  gameOver = createSprite(300, 200);
  gameOver.addImage(gameOverImg);
  gameOver.visible = false;
  gameOver.scale = 0.5;

  restart = createSprite(300, 250);
  restart.addImage(restartImg);
  restart.visible = false;
  restart.scale = 0.5;
}

// ==========================================
// DRAW: Bucle principal del juego
// ==========================================
function draw() {
  background("#F7F7B6");

  if (gameState === "play") {
    
    // 1. Movimiento infinito del suelo
    if (ground.x < 0) {
      ground.x = width / 2; 
    }

    // 2. Salto y Gravedad
    // Solo salta si está tocando el suelo (y >= 150)
    if (keyDown("space") && trex.y >= 150) {
      trex.velocityY = -12;
    }
    trex.velocityY = trex.velocityY + 0.7;

    // 3. Colisión con el suelo invisible
    trex.collide(invisibleGround);

    // 4. Generar obstáculos y nubes
    spawnObstacles();
    spawnClouds();

    // 5. Detectar choque con cactus
    // Gracias al setCollider más pequeño, solo chocará si de verdad lo toca
    if (obstaclesGroup.isTouching(trex)) {
      gameState = "end";
    }

  } else if (gameState === "end") {
    ground.velocityX = 0;
    trex.velocityY = 0;
    obstaclesGroup.setVelocityXEach(0);
    cloudsGroup.setVelocityXEach(0);
    
    trex.changeAnimation("choque");
    gameOver.visible = true;
    restart.visible = true;
  }

  drawSprites();
}

// ==========================================
// FUNCIÓN: Generar Obstáculos
// ==========================================
function spawnObstacles() {
  if (frameCount % 80 === 0 && gameState === "play") {
    let obstacle = createSprite(600, 180, 20, 50);
    obstacle.velocityX = -3;
    obstacle.scale = 0.5;
    obstacle.lifetime = 250;

    // ¡AQUÍ TAMBIÉN! Hacemos la caja de colisión del cactus más pequeña
    obstacle.setCollider("rectangle", 0, 5, 10, 20);

    let ran = Math.round(random(1, 6));
    switch(ran) {
      case 1: obstacle.addImage(obstacle1); break;
      case 2: obstacle.addImage(obstacle2); break;
      case 3: obstacle.addImage(obstacle3); break;
      case 4: obstacle.addImage(obstacle4); break;
      case 5: obstacle.addImage(obstacle5); break;
      case 6: obstacle.addImage(obstacle6); break;
      default: break;
    }
    obstaclesGroup.add(obstacle);
  }
}

// ==========================================
// FUNCIÓN: Generar Nubes
// ==========================================
function spawnClouds() {
  if (frameCount % 100 === 0 && gameState === "play") {
    let cloud = createSprite(600, 50, 40, 10);
    cloud.y = Math.round(random(30, 100));
    cloud.addImage(cloudImg);
    cloud.scale = 0.5;
    cloud.velocityX = -2;
    
    cloudsGroup.add(cloud);
  }
}